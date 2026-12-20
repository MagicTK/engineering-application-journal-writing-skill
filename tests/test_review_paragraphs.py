"""Synthetic, non-manuscript examples for paragraph review."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
CMD = ROOT / "scripts" / "review_paragraphs.py"


class ParagraphReviewTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.entry = self.root / "main.tex"

    def read(self, source, *args, target=None, status=0, directory=False):
        item = target or self.entry
        item.write_text(source, encoding="utf-8")
        before = item.read_bytes()
        result = subprocess.run(
            [sys.executable, "-B", str(CMD), str(self.root if directory else item), *args],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", timeout=8,
        )
        self.assertEqual(item.read_bytes(), before)
        self.assertEqual(result.returncode, status, result.stderr[:350])
        self.assertFalse(any(p.suffix in [".aux", ".log", ".pdf"] for p in self.root.iterdir()))
        return json.loads(result.stdout) if status in (0, 1) else result.stderr

    def test_indirect_figure_openings(self):
        examples = [
            r"Figure~\ref{fig:air} shows a valve.", "In Fig. 2, the pressure rises.",
            "As shown in Figures 3 and 4, the inlet temperature varies.",
            "The example in Fig. 1 compares two valves.", "由图 1 可见，阀门没有完全关闭。",
            r"\noindent\textbf{Fig.}~\ref{fig:air} compares two cases.",
            r"\Cref{fig:air} depicts a pump.", "Panel (a) of Fig. 3 illustrates the line.",
            "The results presented in Fig. 4 show a shift.", "如图所示，温度下降。",
        ]
        data = self.read("\n\n".join(examples))
        self.assertEqual(len(data["findings"]), len(examples))
        self.assertTrue(all(hit["category"] == "figure_opening" for hit in data["findings"]))

    def test_table_caption_code_and_reference(self):
        doc = r"""\begin{document}
\section{Introduction}
A pressure decrease may reflect a change in flow (Fig.~\ref{fig:flow}).

\begin{figure*}
\caption{Figure 1. An experimental comparison.}
\end{figure*}
\begin{table}
\caption{Figure count per unit.}
\end{table}

Figure of merit estimates depend on the operating point.

\begin{verbatim}
Figure 6.
\end{verbatim}

\begin{thebibliography}{1}
Figure 2.
\end{thebibliography}
"""
        self.assertFalse(self.read(doc, "--strict", directory=True)["needs_review"])

    def test_repeated_openings_and_includes(self):
        (self.root / "parts").mkdir()
        (self.root / "parts/intro.tex").write_text(
            "For signal A, only one sensor is available.\n\n"
            "For signal B, a second sensor is installed.\n\n"
            "For signal C, the time stamp is unknown.\n\n"
            "For the last signal, the valve status is recorded.\n", encoding="utf-8")
        result = self.read("\\section{Introduction}\n\\input{parts/intro}\n", "--strict", status=1)
        self.assertEqual(len(result["findings"]), 1)
        hit = result["findings"][0]
        self.assertEqual(hit["category"], "repeated_opening")
        self.assertEqual([s["line"] for s in hit["starts"]], [1, 3, 5, 7])
        self.assertEqual(hit["file"], "parts/intro.tex")

    def test_paragraphs_not_manual_line_wrapping(self):
        value = "For the first pass, a sensor is held fixed.\nFor the second, a valve is closed.\nFor the third, both vary."
        plan = self.read("\\section{Introduction}\n" + value, "--outline")
        self.assertFalse(plan["needs_review"])
        self.assertEqual(plan["paragraphs"], 1)
        self.assertEqual((plan["outline"][0]["line"], plan["outline"][0]["end_line"]), (2, 4))

    def test_break_at_subsection_and_item(self):
        value = r"""\section{Introduction}
In one case a valve closes.\par In the other it stays open.

\subsection{Maintenance}
In service both units remain in operation.
\begin{enumerate}
\item In the first step the shift is estimated.
\item In the second it is checked.
\end{enumerate}
"""
        self.assertFalse(self.read(value, "--strict")["needs_review"])

    def test_comments_inactive_branches_and_locations(self):
        doc = r"""\section{Introduction}
% Fig. 2 is only a reminder.
\iffalse
Figure 1.
\input{unavailable}
\else
A higher flow can explain the change.
\fi
\begin{comment}
Figure 8.
\end{comment}

Figure 3 shows the flow rate."""
        result = self.read(doc)
        self.assertNotIn("outline", result)
        self.assertEqual([m["line"] for m in result["findings"]], [13])

    def test_split_headers_and_literal_case(self):
        value = r"""\begin{abstract}A valve fault may affect two units.
\end{abstract}
\section{Introduction}
\IEEEPARstart{I}{n}let temperature is available at Station
A. Pressure changes indicate a restriction~\cite{XYZ}.
\section{Motivation}
Earlier work used XYZ.
\section{Experiments}
Station A is measured. XYZ was evaluated.
"""
        d = self.read(value, "--case", "Station A", "--comparison", "XYZ", "--outline")
        self.assertEqual([x["category"] for x in d["findings"]],
                         ["case_before_experiments", "comparison_before_experiments"])
        self.assertIn("Inlet temperature", d["outline"][1]["opening"])

    def test_no_partial_matches(self):
        d = self.read("\\section{Introduction}\nA rate is measured at site A.", "--case", "TE")
        self.assertFalse(d["needs_review"])

    def test_markdown_and_plain_text(self):
        r = self.read("# Introduction\n\nFor A.\n\nFor B.\n\nFor C.\n\n~~~\nFigure 3.\n~~~\n", target=self.root / "intro.md")
        self.assertEqual(len(r["findings"]), 1)
        self.assertEqual(r["findings"][0]["category"], "repeated_opening")
        s = self.read("The flow falls (Fig. 2).\n\n如图 2 所示，压力升高。", target=self.root / "plain.txt")
        self.assertEqual(s["findings"][0]["line"], 3)

    def test_does_not_follow_external_or_missing_inputs(self):
        for value in ("../secret", "/an-absolute-entry", "other.bin", "absent", "main"):
            with self.subTest(value=value):
                self.assertIn("error", self.read("\\input{" + value + "}", status=2))

    def test_excluded_abbreviation_is_not_a_hit(self):
        doc = "\\section{Introduction}\nSensors are compared~\\cite{StationA}. See \\href{StationA}{this report}."
        self.assertFalse(self.read(doc, "--case", "StationA")["needs_review"])

    def test_blank_file_requires_manual_review(self):
        self.assertIn("No body text found", self.read("% Notes only\n", status=2))

    def test_natural_first_sentence_allows_later_figure(self):
        r = self.read("The temperature rise falls when throughput increases. Figure 4 shows an example.")
        self.assertFalse(r["needs_review"])


if __name__ == "__main__":
    unittest.main()

