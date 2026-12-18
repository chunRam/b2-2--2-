import unittest

from src.branch import branch_name


class BranchTests(unittest.TestCase):
    def test_words(self):
        self.assertEqual(branch_name(" A ", "Add  Tests"), "feature/a-add-tests")

    def test_invalid_ref(self):
        for topic in ("", "a/b", "..", "a--b", "-a", "a."):
            with self.subTest(topic=topic), self.assertRaises(ValueError):
                branch_name("a", topic)

    def test_multiline(self):
        with self.assertRaises(ValueError):
            branch_name("a", "add\ntests")
