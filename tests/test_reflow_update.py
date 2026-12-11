import unittest
from ado_pr_pull import insight, update

OLD = "static const T p =\n{\n    .a = {4,0},\n    .b = 1.2,\n    .c = 4\n};\nint x;\n"
NEW = "static const T p = {\n    .a = {4, 0},\n    .b = 1.2, .c = 4\n};\nint x;\n"


class Reflow(unittest.TestCase):
    def test_split_initialiser_is_not_churn(self):
        self.assertEqual(insight._counts(OLD, NEW, True, True), (0, 0))

    def test_without_flag_it_counts(self):
        self.assertNotEqual(insight._counts(OLD, NEW, True, False), (0, 0))

    def test_changed_value_still_counts(self):
        self.assertNotEqual(insight._counts(OLD, NEW.replace("= 4", "= 5"), True, True), (0, 0))

    def test_changed_comment_still_counts(self):
        self.assertNotEqual(insight._counts("a(1); // x\n", "a(1);\n// y\n", True, True), (0, 0))


class Update(unittest.TestCase):
    def test_zip_copy_skips_quietly(self):
        orig = update.is_checkout
        update.is_checkout = lambda: False
        try:
            self.assertIsNone(update.notice())
            self.assertFalse(update.update()[0])
        finally:
            update.is_checkout = orig


if __name__ == "__main__":
    unittest.main()


class MixedBlock(unittest.TestCase):
    def test_reflow_next_to_a_real_change(self):
        old = "int a = 4;\n" + OLD
        new = "int a = 5;\n" + NEW
        self.assertEqual(insight._counts(old, new, True, True), (1, 1))


class ViewerFeatures(unittest.TestCase):
    """Cheap guards that the new viewer parts exist and are wired in."""

    def test_parts_present(self):
        from ado_pr_pull.viewer import render_page
        html = render_page({"pr": {"id": 1, "title": "t", "repo": "P/R"}, "iterations": [], "files": [], "threads": []})
        for name in ("checklistPanel", "summaryMd", "searchView", "wordRanges", "Word highlights"):
            self.assertIn(name, html)

    def test_no_em_dash_in_generated_summary_code(self):
        from ado_pr_pull.viewer import VIEWER_DIR
        self.assertNotIn("—", (VIEWER_DIR / "10b_checklist.js").read_text("utf-8"))
