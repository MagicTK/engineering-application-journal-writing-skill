"""Check terminology prompts without replacing user text or touching a paper."""
from pathlib import Path
import importlib.util
import unittest

HERE = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("terminology", HERE / "scripts/audit_terminology.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class OperationNameTests(unittest.TestCase):
    def review(self, text):
        result = MODULE.audit(text)
        self.assertEqual(result["mode"], "review_candidates_only")
        return {item["rule"]: item for item in result["candidates"]}

    def test_rate_group_is_identifiable(self):
        report = self.review("Cross-rate attention uses measurements from the other rate groups.")
        item = report["attention-domain"]
        self.assertEqual(item["occurrences"][0]["term"], "Cross-rate attention")
        self.assertIn("keys", item["question"])
        self.assertIn("values", item["question"])
        self.assertNotIn("variable-role", report)

    def test_undefined_variable_role_needs_a_definition(self):
        report = self.review("A donor variable provides the missing values.")
        self.assertEqual(report["variable-role"]["count"], 1)
        self.assertIn("selection", report["variable-role"]["question"])

    def test_attention_and_variable_roles_are_separate(self):
        report = self.review("Donor attention combines the two signals.")
        self.assertIn("attention-domain", report)
        self.assertIn("variable-role", report)

    def test_action_has_an_object(self):
        report = self.review("Fit the probes after training.")
        self.assertIn("actor-and-object", report)
        self.assertNotIn("actor-and-object", self.review("Estimate the coefficients from the sensor history."))

    def test_legs_of_the_comparison_are_explicit(self):
        report = self.review("Compare two views of the window.")
        self.assertIn("submodule-function", report)
        text = "Compare the original measurements with the retained subset."
        self.assertNotIn("submodule-function", self.review(text))

    def test_named_hierarchy_is_a_review_candidate(self):
        report = self.review("Hierarchical aggregation first combines features within each unit.")
        self.assertIn("module-purpose", report)
        self.assertNotIn("module-purpose", self.review("A pressure response lasted three seconds."))

    def test_figure_label_and_citation_are_not_prose(self):
        source = r"\label{donor}\cite{recipient}" + "\n% Donor attention\nA pressure trace."
        report = self.review(source)
        self.assertNotIn("variable-role", report)
        self.assertNotIn("attention-domain", report)

    def test_link_identifiers_are_not_module_names(self):
        report = self.review(r"\hypertarget{donor}{Cross-rate attention} \hyperlink{recipient}{diagram}")
        self.assertNotIn("variable-role", report)
        self.assertIn("attention-domain", report)

    def test_wrapped_clause_retains_the_source_lines(self):
        report = self.review("The cross-rate\nattention weights are normalized over the remaining groups.")
        item = report["attention-domain"]["occurrences"][0]
        self.assertEqual((item["line"], item["end_line"]), (1, 2))


if __name__ == "__main__":
    unittest.main()
