import unittest

from src.commit import commit_title


class CommitTests(unittest.TestCase):
    def test_title(self):
        self.assertEqual(commit_title("fix", " 이슈 번호 0 거부 "), "fix: 이슈 번호 0 거부")

    def test_invalid(self):
        for kind, subject in [("type", "입력 확인"), ("feat", " "), ("fix", "a\nb")]:
            with self.subTest(kind=kind, subject=subject), self.assertRaises(ValueError):
                commit_title(kind, subject)

    def test_vague_title(self):
        for title in ("UPDATE", " fix ", "bug   fix", "WIP", "temp", "final", "edit file"):
            with self.subTest(title=title), self.assertRaises(ValueError):
                commit_title("fix", title)
