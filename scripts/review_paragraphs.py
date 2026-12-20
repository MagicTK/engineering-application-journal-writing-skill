#!/usr/bin/env python3
"""Review paragraph openings and connections in a local draft. Python 3.9+.

Read only the specified document and its literal in-tree LaTeX inclusions.
No compilation, rewriting, external requests or scoring of the writing.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys
from collections import Counter

if __package__:
    from .audit_terminology import visible_lines, strip_comment, prose_lines, PROSE_BOUNDARY
else:
    from audit_terminology import visible_lines, strip_comment, prose_lines, PROSE_BOUNDARY

SECTION = re.compile(
    r"\\(?P<type>(?:sub)*section|paragraph|chapter)\*?(?:\s*\[[^]]*\])?\s*"
    r"\{(?P<title>(?:[^{}]|\{[^{}]*\})*)\}"
)
IGNORE = re.compile(
    r"\\begin\s*\{((?:figure|figurehere|table|algorithm(?:ic)?|tikzpicture|tabularx?|"
    r"longtable|keyword[s]?|IEEEkeywords|lstlisting|verbatim|minted|equation|"
    r"align(?:at)?|flalign|multline|gather|displaymath|abstractgraph|graphicalabstract)\*?)\}"
)
INSERT = re.compile(r"\\(?:input|include)\s*\{([^{}]+)\}")
FIGURE = re.compile(
    r"(?ix)^(?:(?:as\s+)?(?:can\s+be\s+|is\s+)?(?:shown|seen|depicted|illustrated|"
    r"reported|presented|summarized|indicated|demonstrated|displayed|plotted|"
    r"described|given|observed)\s+)?"
    r"(?:(?:as\s+(?:we|one)\s+can\s+see\s+)?(?:see|in|from|on|according\s+to|"
    r"referring\s+to|based\s+on)\s+)?"
    r"(?:(?:stage|part|panel|case|step|the\s+(?:first|second|upper|lower)\s+panel)"
    r"\s*[\w()-]*\s+(?:in|of)\s+)?"
    r"(?:fig(?:ure)?s?\b(?!\s+of\s+merit)\.?|(?:由|从|见|如|参见|根据)?图(?:中|示|所示|\s*(?:\d|[一二三四五六七八九十])))"
)
PROXY = re.compile(
    r"(?i)^(?:the\s+)?(?:example|scheme|illustration|diagram|plot|panel|curve|"
    r"arrangement|results?|comparison|structure|process|data|framework|architecture)"
    r"(?:\s+(?:shown|presented|reported|illustrated|depicted|displayed))?"
    r"\s+(?:in|of|from)\s+fig(?:ure)?s?\b\.?"
)
START = re.compile(
    r"(?i)^(for|in|by|with|to|as|from|under|when|on|using|given|consider|existing|"
    r"although|this|these|the proposed|we|studies on)\b|^(针对|对于|随着|基于|本文|为了|在)"
)
# The labels are only aids for locating author-defined experimental details.
SECTIONS = (
    ("conclusion", r"conclu|future work|结论|总结"),
    ("introduction", r"introduct|related work|literature review|引言|绪论|相关工作"),
    ("motivation", r"motivation|problem (?:description|statement|formulation|definition)|动机|问题描述|问题定义"),
    ("experiment", r"case stud|experiment|evaluation|industrial application|results|discussion|实验|案例|结果"),
    ("abstract", r"^abstract\b|摘要"),
)
MAX_BYTES = 12_000_000


def lines(path: Path):
    """Keep file names and physical line numbers across literal includes."""
    if path.is_dir():
        path = path / "main.tex"
    if path.is_symlink():
        raise ValueError("Use the actual manuscript path")
    root = path.resolve().parent
    total = 0
    visits = 0
    tex = path.suffix.lower() == ".tex"

    def visit(file: Path, trail: tuple[Path, ...]):
        nonlocal total, visits
        if file.is_symlink() or file.resolve() != file.absolute() or not file.resolve().is_relative_to(root):
            raise ValueError("Use a regular manuscript file below the entry directory")
        if file in trail or len(trail) >= 20:
            raise ValueError("Recursive or excessively deep include")
        if not file.is_file() or file.suffix.lower() not in ((".tex",) if tex else (".md", ".txt")):
            raise ValueError("Expected a local .tex file, .md file or .txt file")
        total += file.stat().st_size
        visits += 1
        if total > MAX_BYTES or visits > 300:
            raise ValueError("Review the manuscript in smaller parts")
        name = file.relative_to(root).as_posix()
        src = file.read_text(encoding="utf-8-sig")
        raw = src.splitlines()
        in_verbatim = None
        for n, line in visible_lines(src, tex=tex):
            if not tex:
                yield name, n, line, False
                continue
            if in_verbatim:
                if r"\end{" + in_verbatim + "}" in line:
                    in_verbatim = None
                continue
            match = re.search(r"\\begin\{(verbatim\*?|minted|lstlisting)\}", line)
            if match:
                if r"\end{" + match[1] + "}" not in line:
                    in_verbatim = match[1]
                continue
            if not line.strip() and raw[n - 1].strip():
                continue
            part = strip_comment(raw[n - 1])
            continuation = len(part) < len(raw[n - 1]) and bool(part.strip()) and not part[-1:].isspace()
            offset = 0
            for match in INSERT.finditer(line):
                if line[offset:match.start()].strip():
                    yield name, n, line[offset:match.start()], False
                p = Path(match[1].strip())
                if p.is_absolute() or ".." in p.parts or not p.name or "\\" in match[1]:
                    raise ValueError("Only literal relative includes in the manuscript directory are supported")
                if not p.suffix:
                    p = p.with_suffix(".tex")
                if p.suffix.lower() != ".tex":
                    raise ValueError("Expected a .tex include")
                options = [root / p, file.parent / p]
                sub = next((q for q in options if q.is_file()), None)
                if sub is None:
                    raise ValueError(f"Missing included source at {name} line {n}")
                yield from visit(sub, trail + (file,))
                offset = match.end()
            if not offset or line[offset:].strip():
                yield name, n, line[offset:], continuation

    yield from visit(root / path.name, ())


def identify(title: str, default: str) -> str:
    for section, pattern in SECTIONS:
        if re.search(pattern, title, re.I):
            return section
    return default


def cleaned(value: str, tex: bool) -> str:
    if not tex:
        return re.sub(r"[*'#_>\x60]", "", value).strip()
    value = re.sub(r"\\IEEEPARstart\s*\{([^{}]*)\}\s*\{([^{}]*)\}", r"\1\2", value)
    value = re.sub(r"\\(?:autoref|[cC]ref)\*?\s*\{(?:fig|figure)[^{}]*\}", "Figure 0", value, flags=re.I)
    value = re.sub(r"\\(?:ref|pageref)\*?\s*\{[^{}]+\}", "0", value)
    value = re.sub(r"\\(?:noindent|indent|ignorespaces|protect|FloatBarrier|bfseries|itshape|tightlist|"
                   r"maketitle|raggedbottom|smallskip|bigskip|medskip|clearpage|newpage)\b", "", value)
    value = re.sub(r"\\(?:begin|end)\{(?:frontmatter|itemize|description|enumerate|document)\}", "", value)
    value = prose_lines([(1, value)])[0][1].replace(PROSE_BOUNDARY, " ")
    value = value.replace("~", " ").replace(r"\-", "").replace(r"\%", "%")
    return re.sub(r"[\s\u00a0]+", " ", value).strip(" {}")


def paragraphs(path: Path):
    tex = path.is_dir() or path.suffix.lower() == ".tex"
    part, group = "body", 0
    exclude = None
    fence = False
    preamble = False
    acc = []

    def flush():
        if not acc:
            return {}
        source, line = acc[0][:2]
        last, end = acc[-1][:2]
        text = "".join(p[2] + ("" if p[3] else " ") for p in acc).strip()
        acc.clear()
        value = re.sub(r'^(?:\s*(?:\([a-z0-9]+\)|\d+[.)]|[-–•]|[“‘"(\[]))+\s*', "", text, flags=re.I)
        if not value:
            return {}
        return dict(file=source, line=line, end_file=last, end_line=end, section=part, group=group, text=value)

    for file, n, raw, join in lines(path):
        if not tex:
            if re.match(r"^\s*(?:\x60{3,}|~~~)", raw):
                fence = not fence
                yield flush()
                continue
            if fence:
                continue
            if re.match(r"^\s*(?:!\[|\|)", raw):
                yield flush()
                continue
            title = re.match(r"^\s*#{1,6}\s+(.+?)\s*$", raw)
            if title:
                yield flush()
                group += 1
                part = identify(title[1], "body")
                continue
        if tex:
            if r"\documentclass" in raw:
                preamble = True
            if r"\begin{document}" in raw:
                raw = raw.split(r"\begin{document}", 1)[1]
                preamble = False
            if preamble:
                continue
            if exclude:
                if r"\end{" + exclude + "}" in raw:
                    exclude = None
                continue
            if re.match(r"^\s*\\(?:bibliography\{|end\{document\}|begin\{thebibliography\})", raw):
                break
            if r"\begin{abstract}" in raw:
                yield flush()
                part, raw = "abstract", raw.split(r"\begin{abstract}", 1)[1]
                group += 1
            begin = IGNORE.search(raw)
            if begin:
                yield flush()
                if r"\end{" + begin[1] + "}" not in raw:
                    exclude = begin[1]
                continue
            heading = SECTION.search(raw)
            if heading:
                yield flush()
                group += 1
                major = heading["type"] in ("chapter", "section")
                part = identify(heading["title"], "body" if major else part)
                raw = raw[heading.end():]
            if re.match(r"^\s*\\(?:caption|includegraphics|bibliographystyle|newcommand|renewcommand|def|setlength|vspace)\b", raw):
                continue
        end_abs = tex and r"\end{abstract}" in raw
        if end_abs:
            raw = raw.split(r"\end{abstract}", 1)[0]
        if tex and re.search(r"\\(?:begin|end)\{(?:itemize|enumerate|description)\}", raw):
            yield flush()
            group += 1
        fragments = re.split(r"\\(?:par|item)\b(?:\[[^\]]*\])?", raw) if tex else [raw]
        for i, fragment in enumerate(fragments):
            if i or not fragment.strip():
                yield flush()
            value = cleaned(fragment, tex)
            if value:
                acc.append((file, n, value, join))
        if end_abs:
            yield flush()
            part = "body"
            group += 1
    yield flush()


def review(path: Path, *, outline=False, cases=(), comparisons=()):
    ps = [r for r in paragraphs(path) if r]
    if not ps:
        raise ValueError("No body text found. Check the entry file and section markup.")
    terms = []
    for code, names in (("case_before_experiments", cases), ("comparison_before_experiments", comparisons)):
        for term in names:
            if not term.strip():
                raise ValueError("Use a non-empty case or comparison name")
            terms.append((code, re.compile(r"(?<!\w)" + re.escape(term.strip()) + r"(?!\w)", re.I)))
    flags, run, plan = [], [], []
    for i, p in enumerate(ps, 1):
        text = p["text"]
        pos = {key: p[key] for key in ("file", "line", "end_file", "end_line", "section")}
        pos["paragraph"] = i
        hit = FIGURE.match(text) or PROXY.match(text)
        if hit:
            flags.append(dict(pos, category="figure_opening", term=hit[0].strip()))
        opening = START.match(text)
        token = opening[0].casefold() if opening else ""
        if not token or p["section"] != "introduction":
            run.clear()
        else:
            if run and (token != run[-1][0] or p["group"] != run[-1][1]):
                run.clear()
            run.append((token, p["group"], pos))
            if len(run) == 3:
                flags.append(dict(run[0][2], category="repeated_opening", term=token,
                                  starts=[dict(file=a[2]["file"], line=a[2]["line"]) for a in run]))
            elif len(run) > 3:
                for prev in reversed(flags):
                    if prev["category"] == "repeated_opening":
                        prev["starts"].append(dict(file=p["file"], line=p["line"]))
                        break
        if p["section"] in ("abstract", "introduction", "motivation"):
            for category, pattern in terms:
                match = pattern.search(text)
                if match:
                    flags.append(dict(pos, category=category, term=match[0]))
        if outline:
            plan.append(dict(pos, opening=text[:105], ending=text[-105:] if len(text) > 105 else ""))
    report = dict(paragraphs=len(ps), sections=dict(Counter(p["section"] for p in ps)),
                  findings=flags, needs_review=bool(flags))
    if outline:
        report["outline"] = plan
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="TeX entry, directory with main.tex, Markdown or plain text")
    parser.add_argument("--case", action="append", default=[], help="Literal validation case name, repeat to add names")
    parser.add_argument("--comparison", action="append", default=[], help="Literal comparison name, repeat as needed")
    parser.add_argument("--outline", action="store_true", help="Show opening and closing excerpts locally")
    parser.add_argument("--strict", action="store_true", help="Return status 1 for review findings")
    args = parser.parse_args()
    try:
        result = review(args.path, outline=args.outline, cases=args.case, comparisons=args.comparison)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return int(args.strict and result["needs_review"])


if __name__ == "__main__":
    sys.exit(main())
