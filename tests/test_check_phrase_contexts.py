"""Offline phrase checks using synthetic inputs. No PDF dependency is required."""

import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("phrase_check", ROOT / "scripts/check_phrase_contexts.py")
CHECK = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECK)


class PhraseContextTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name)

    def run_check(self, *argv, expected=0):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            self.assertEqual(CHECK.main(list(map(str, argv))), expected)
        self.assertEqual(err.getvalue(), "")
        self.assertNotIn(str(self.path), out.getvalue())
        return json.loads(out.getvalue())

    def test_variants_pages_and_privacy(self):
        eng = self.path / "private.txt"
        eng.write_text("Front matter\fExtract cross-\nrate fea-\ntures. Secret text.\n"
                       "R E F E R E N C E S\nUnused phrase.\fUnused phrase.", encoding="utf-8")
        method = self.path / "second.md"
        method.write_text("Extract cross rate fea\u00adtures. Unused phrases.", encoding="utf-8")
        r = self.run_check("--engineering", eng, "--method", method,
                           "--phrase", "extract cross-rate features", "--phrase", "unused phrase")
        self.assertEqual(r["sources"][0]["pages_by_candidate"], [[2], []])
        self.assertEqual(r["sources"][1]["pages_by_candidate"], [[1], []])
        first, second = r["candidates"]
        self.assertEqual(first["combined"]["works"], 2)
        self.assertEqual(first["method"]["review"], "few_hits_review_context")
        self.assertEqual(second["combined"]["review"], "no_hits_review_coverage")
        for word in ("private.txt", "Secret", "extract cross", "second.md"):
            self.assertNotIn(word, json.dumps(r))

    def test_work_identity_and_groups(self):
        a, b, c = [self.path / (x + ".txt") for x in "abc"]
        a.write_text("Process variables.", encoding="utf-8")
        b.write_text("Process vari-\nables.", encoding="utf-8")
        c.write_text("Process variables in a later edition.", encoding="utf-8")
        r = self.run_check("--engineering", a, "--engineering", f"work1={c}",
                           "--method", f"work1={b}", "--phrase", "process variables")
        self.assertEqual(r["works"], {"engineering": 1, "method": 1, "combined": 1})
        self.assertEqual(r["candidates"][0]["combined"]["works"], 1)
        self.assertNotIn("work1", json.dumps(r))

    def test_unreadable_source_and_no_text(self):
        pdf = self.path / "secret.PDF"
        pdf.touch()
        text = self.path / "paper.txt"
        text.write_text("Observed temperatures.", encoding="utf-8")
        empty = self.path / "blank.md"
        empty.touch()
        with patch.object(CHECK.corpus, "pdf_pages", side_effect=ValueError(str(pdf))):
            r = self.run_check("--engineering", self.path, "--method", text,
                               "--phrase", "flow rate", expected=1)
        self.assertEqual(r["coverage"], "partial")
        self.assertEqual({s["reason"] for s in r["skipped"]}, {"unreadable", "no_searchable_text"})
        self.assertNotIn(pdf.name, json.dumps(r))

    def test_sparse_pdf_nuls_preserve_search_without_guessing_missing_letters(self):
        a = self.path / "paper.pdf"
        a.touch()
        pages = ["A pressure signal.\x00", "Pres\x00sure signal.\x00\x00"]
        with patch.object(CHECK.corpus, "pdf_pages", return_value=pages):
            r = self.run_check("--engineering", a, "--method", a, "--phrase", "pressure signal")
        self.assertEqual(r["sources"][0]["pages_by_candidate"], [[1]])
        self.assertEqual(r["sources"][0]["pages_with_missing_glyphs"], [1, 2])

    def test_corrupt_pdf_page_keeps_other_page_numbers_and_binary_text_is_rejected(self):
        a = self.path / "paper.pdf"
        a.touch()
        broken = self.path / "binary.txt"
        broken.write_bytes(b"pressure signal\x00")
        pages = ["pressure signal" + "\x00" * 10, "pressure signal"]
        with patch.object(CHECK.corpus, "pdf_pages", return_value=pages):
            r = self.run_check("--engineering", a, "--method", broken,
                               "--phrase", "pressure signal", expected=1)
        self.assertEqual(r["coverage"], "partial")
        self.assertEqual(r["sources"][0]["pages_by_candidate"], [[2]])
        self.assertEqual(r["skipped"][0]["pages"], [1])
        self.assertEqual(r["works"]["method"], 0)

    def test_pdf_terms_file_and_opt_in(self):
        a = self.path / "paper.pdf"
        a.touch()
        terms = self.path / "terms.txt"
        terms.write_text("# variations\nmeasure pressure\n", encoding="utf-8")
        with patch.object(CHECK.corpus, "pdf_pages", return_value=["Intro", "Measure pressure."]):
            r = self.run_check("--engineering", self.path, "--method", a,
                               "--terms", terms, "--show-phrases", "--show-filenames")
        self.assertEqual(r["works"]["combined"], 1)
        self.assertEqual(r["sources"][0]["pages_by_candidate"], [[2]])
        self.assertEqual(r["sources"][0]["file"], a.name)
        self.assertEqual(r["candidates"][0]["phrase"], "measure pressure")


if __name__ == "__main__":
    unittest.main()
