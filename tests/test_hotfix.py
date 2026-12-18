"""핫픽스 브랜치 규칙과 명령줄의 입력 검사를 확인한다."""

import unittest

from src.hotfix import hotfix_name
from tests.test_cli import invoke


class HotfixTests(unittest.TestCase):
    def test_name(self):
        self.assertEqual(hotfix_name(42, " Reject  Zero "), "hotfix/42-reject-zero")
        self.assertEqual(hotfix_name(1, "API-v2"), "hotfix/1-api-v2")

    def test_invalid_issue_number(self):
        for value in (0, -1, True, 1.5, "42"):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "이슈 번호"):
                hotfix_name(value, "Reject Zero")

    def test_invalid_topic(self):
        for value in ("  ", "bad/ref", "bad--ref", "two\nlines", "two\rlines"):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "주제"):
                hotfix_name(42, value)

    def test_cli(self):
        result = invoke("hotfix", "42", "Reject Zero")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "hotfix/42-reject-zero\n")
        self.assertEqual(result.stderr, "")

    def test_cli_errors(self):
        for number, topic, hint in (("0", "Fix", "이슈 번호"), ("42", "bad/ref", "주제")):
            with self.subTest(number=number, topic=topic):
                result = invoke("hotfix", number, topic)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn(hint, result.stderr)
                self.assertNotIn("담당자", result.stderr)
                self.assertNotIn("Traceback", result.stderr)
