#!/usr/bin/env python3
"""Compare literal phrases in two curated local collections (Python 3.9+).

Pass --engineering and --method once per directory or file. Use the same
WORK=FILE tag for known versions of one paper, even across collections.
An explicit tag applies to one file only. Text pages are form-feed delimited.
PDF extraction requires pypdf. No excerpts, labels or paths are emitted by
default. Candidate numbers follow --phrase order, then the optional terms file.

Example:
  python3 scripts/check_phrase_contexts.py --engineering papers --method methods \
      --phrase "process variables" --phrase "extract temporal features"

Output is JSON on stdout. Exit 1 means incomplete coverage, 2 invalid input.
Zero matches alone never cause failure. Verify authorship and meaning by hand.
"""

from __future__ import annotations

import argparse
import contextlib
import hashlib
import io
import json
import os
from pathlib import Path
import re
import sys
import unicodedata
import warnings

if __name__ == "__main__":
    sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
try:
    import extract_terminology_evidence as corpus
finally:
    sys.path.pop(0)

GROUPS = ("engineering", "method")
TYPES = {".pdf", ".txt", ".md"}
# Retain an ambiguous line break until matching. Both "mea-\nsured" and
# "cross-\nrate" occur in PDF exports, sometimes in the very same phrase.
WRAP = re.compile(r"(?<=\w)[-\u2010\u2011\u00ad][ \t]*\n[ \t]*(?=\w)")
BREAK = "\u00ad"


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKC", text.replace("\r\n", "\n").replace("\r", "\n"))
    return " ".join(WRAP.sub(BREAK, text).split())


def wrapped_pattern(phrase: str) -> re.Pattern:
    words = re.split(r"[\s\-\u2010-\u2015]+", phrase)
    parts = [(BREAK + "?").join(map(re.escape, word)) for word in words]
    joined = r"[\s\-\u2010-\u2015\u00ad]+".join(parts)
    return re.compile(rf"(?<![\w\u00ad]){joined}(?![\w\u00ad])", re.I)


def read_pages(path: Path) -> list[str]:
    if path.suffix.lower() != ".pdf":
        return path.read_text(encoding="utf-8-sig").split("\f")
    # Malformed PDFs may trigger library diagnostics containing document text.
    with warnings.catch_warnings(), contextlib.redirect_stderr(io.StringIO()), \
            contextlib.redirect_stdout(io.StringIO()):
        warnings.simplefilter("ignore")
        return corpus.pdf_pages(path)


def pdf_text(pages: list[str]) -> tuple[list[str], list[int], list[int]]:
    """Keep page numbers and avoid joining words across unknown PDF glyphs."""
    cleaned, uncertain, skipped = [], [], []
    for number, page in enumerate(pages, 1):
        count = page.count("\x00")
        # Treat repeated NUL runs or dense corruption as a page-level failure.
        # This is a screening heuristic, not an OCR or encoding repair.
        if "\x00" * 3 in page or (count >= 4 and count * 100 > len(page)):
            skipped.append(number)
            cleaned.append("")
        elif count:
            uncertain.append(number)
            cleaned.append(page.replace("\x00", "\ufffd"))
        else:
            cleaned.append(page)
    return cleaned, uncertain, skipped


def locate(pages: list[str], patterns: list[tuple]) -> list[list[int]]:
    hits = [[] for _ in patterns]
    for number, page in enumerate(pages, 1):
        heading = corpus.REFERENCE_HEADING.search(page)
        body = normalize(page[:heading.start()] if heading else page)
        for positions, (regular, wrapped) in zip(hits, patterns):
            if (wrapped if BREAK in body else regular).search(body):
                positions.append(number)
        if heading:
            break
    return hits


def scan(args, phrases: list[str]) -> dict:
    patterns = [(corpus.term_pattern(p), wrapped_pattern(p)) for p in phrases]
    documents = []
    issues = []
    # Link normalized duplicates and tagged versions transitively, tracking
    # membership in both collections without counting a shared work twice.
    parents = {}

    def root(key):
        parents.setdefault(key, key)
        while parents[key] != key:
            parents[key] = parents[parents[key]]
            key = parents[key]
        return key

    def issue(group, reason, path):
        record = {"group": group, "reason": reason}
        if args.show_filenames:
            record["file"] = path.name
        issues.append(record)

    def add(group, path, tag):
        try:
            if not path.is_file() or path.suffix.lower() not in TYPES:
                issue(group, "unsupported_or_missing", path)
                return
            pages = read_pages(path)
        except ModuleNotFoundError:
            issue(group, "missing_pdf_dependency", path)
            return
        except Exception:
            issue(group, "unreadable", path)
            return
        uncertain, damaged = [], []
        if path.suffix.lower() == ".pdf":
            pages, uncertain, damaged = pdf_text(pages)
            if damaged:
                issue(group, "damaged_pdf_pages", path)
                issues[-1]["pages"] = damaged
        body = normalize(" ".join(pages)).replace(BREAK, "").casefold()
        if not body or "\x00" in body:
            issue(group, "no_searchable_text", path)
            return
        key = hashlib.sha256(body.encode("utf-8")).digest()
        if tag:
            parents[root(tag)] = root(key)
        documents.append((group, path, key, locate(pages, patterns), uncertain))

    for group in GROUPS:
        for source in getattr(args, group):
            tag, separator, name = source.partition("=")
            if Path(source).expanduser().exists():
                separator = ""
            path = Path(name if separator else source).expanduser()
            if not path.is_dir():
                add(group, path, tag if separator else "")
                continue
            if separator:
                raise ValueError("A work label must identify a file.")
            for folder, dirs, files in os.walk(
                    path, onerror=lambda exc: issue(group, "unreadable_directory", path)):
                dirs.sort()
                for name in sorted(files):
                    child = Path(folder) / name
                    if child.suffix.lower() in TYPES and not child.is_symlink():
                        if args.terms is None or child.resolve() != args.terms.resolve():
                            add(group, child, "")

    ids = {}
    evidence = {key: [set() for _ in phrases] for key in (*GROUPS, "combined")}
    membership = {key: set() for key in GROUPS}
    sources = []
    for group, path, key, hits, uncertain in documents:
        number = ids.setdefault(root(key), len(ids) + 1)
        membership[group].add(number)
        item = {"group": group, "work": number, "pages_by_candidate": hits}
        if uncertain:
            item["pages_with_missing_glyphs"] = uncertain
        if args.show_filenames:
            item["file"] = path.name
        sources.append(item)
        for i, pages in enumerate(hits):
            if pages:
                evidence[group][i].add(number)
                evidence["combined"][i].add(number)

    candidates = []
    for i, phrase in enumerate(phrases):
        row = {"candidate": i + 1}
        if args.show_phrases:
            row["phrase"] = phrase
        for group, sets in evidence.items():
            count = len(sets[i])
            cue = ("no_hits_review_coverage" if not count else
                   "few_hits_review_context" if count < args.min_works else
                   "review_context")
            row[group] = {"works": count, "review": cue}
        candidates.append(row)
    return {
        "coverage": "partial" if issues or not all(membership.values()) else "complete",
        "works": {g: len(membership[g]) for g in GROUPS} | {"combined": len(ids)},
        "min_works": args.min_works,
        "candidates": candidates,
        "sources": sources,
        "skipped": issues,
        "notes": [
            "Counts use supplied work labels and normalized full-text identity. Verify editions manually.",
            "Page lists follow candidate order. Reference headings are detected heuristically.",
            "Matches ignore case and some hyphenation. Check the physical quantity, operation and scope.",
            "Inspect PDF pages with missing glyphs manually. Damaged pages are skipped without renumbering.",
            "A rare or absent phrase can be valid. Counts cannot establish correctness or novelty.",
        ],
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for group in GROUPS:
        parser.add_argument("--" + group, action="append", required=True, metavar="[WORK=]PATH")
    parser.add_argument("--phrase", action="append", default=[])
    parser.add_argument("--terms", type=Path, help="One candidate per UTF-8 line, # for comments.")
    parser.add_argument("--min-works", type=corpus.positive_int, default=2)
    parser.add_argument("--show-phrases", action="store_true", help="Include the candidate text.")
    parser.add_argument("--show-filenames", action="store_true", help="Include private source basenames.")
    args = parser.parse_args(argv)
    try:
        terms = args.phrase + (corpus.read_terms(args.terms) if args.terms else [])
        phrases = [normalize(p).replace(BREAK, "") for p in terms]
        if not phrases or not all(re.search(r"\w", p) for p in phrases):
            parser.error("Supply at least one nonempty word or phrase.")
        result = scan(args, phrases)
    except (OSError, ValueError, RuntimeError):
        parser.error("Check the UTF-8 terms file, source paths and individual work labels.")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return int(result["coverage"] != "complete")


if __name__ == "__main__":
    sys.exit(main())
