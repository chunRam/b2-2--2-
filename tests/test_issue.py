import unittest

from src.issue import issue_link


class IssueTests(unittest.TestCase):
    def test_link(self):
        self.assertEqual(issue_link(12), "Closes #12")

    def test_range(self):
        for value in (-1, 0):
            with self.subTest(value=value), self.assertRaises(ValueError):
                issue_link(value)

    def test_type(self):
        for value in (True, 1.5, "12"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                issue_link(value)
