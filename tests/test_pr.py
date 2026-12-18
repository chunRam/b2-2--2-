import unittest

from src.pr import pr_body


class BodyTests(unittest.TestCase):
    def test_format(self):
        self.assertEqual(
            pr_body(12, " 변경 ", "이유", "결과"),
            "## 연결 이슈\nCloses #12\n\n## What\n변경\n\n## Why\n이유\n\n## How\n결과",
        )

    def test_empty_fields(self):
        for index, label in enumerate(("What", "Why", "How")):
            fields = ["변경", "이유", "결과"]
            fields[index] = "  "
            with self.subTest(label=label), self.assertRaisesRegex(ValueError, label):
                pr_body(1, *fields)
