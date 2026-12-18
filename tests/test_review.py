import unittest

from src.review import review_comment
from tests.test_cli import invoke


class ReviewTests(unittest.TestCase):
    def test_format(self):
        text = review_comment("src/issue.py", 6, " 0도 허용됩니다. ", " 양수만 받으세요. ")
        self.assertEqual(text, "`src/issue.py:6`\n- 위험: 0도 허용됩니다.\n- 제안: 양수만 받으세요.")

    def test_location(self):
        for path in (" ", "/tmp/a", "../src", "src/", "a//b", "a/./b", "a\nb", "a`b", "C:\\a"):
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, "경로"):
                review_comment(path, 1, "위험", "제안")
        for line in (0, -1, True, 1.5, "1"):
            with self.subTest(line=line), self.assertRaisesRegex(ValueError, "줄 번호"):
                review_comment("a.py", line, "위험", "제안")

    def test_cli_path_controls(self):
        for path in ("src/issue.py\n", "\tsrc/file", "file.py\r"):
            with self.subTest(path=path):
                result = invoke("review", path, "1", "--risk", "빈 값", "--suggest", "공백 검사")
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn("파일 경로", result.stderr)

    def test_content(self):
        for bad in ("", "  ", "여러\n줄"):
            with self.subTest(bad=bad):
                with self.assertRaisesRegex(ValueError, "위험"):
                    review_comment("a.py", 1, bad, "제안")
                with self.assertRaisesRegex(ValueError, "제안"):
                    review_comment("a.py", 1, "위험", bad)

    def test_cli(self):
        result = invoke("review", "파일 이름.py", "1", "--risk", "빈 값", "--suggest", "공백 검사")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "`파일 이름.py:1`\n- 위험: 빈 값\n- 제안: 공백 검사\n")
        self.assertEqual(result.stderr, "")

    def test_cli_error(self):
        result = invoke("review", "a.py", "0", "--risk", "빈 값", "--suggest", "공백 검사")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("줄 번호", result.stderr)
        self.assertNotIn("Traceback", result.stderr)
