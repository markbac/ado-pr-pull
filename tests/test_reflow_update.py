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
