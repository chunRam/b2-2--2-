"""사용자가 터미널에서 관찰하는 출력과 종료 코드를 확인한다."""

from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


def invoke(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-m", "src", *args],
        cwd=ROOT, text=True, capture_output=True, timeout=10,
    )


class CommandTests(unittest.TestCase):
    def test_examples(self):
        cases = [
            (["branch", "A", "Add Tests"], "feature/a-add-tests"),
            (["commit", "fix", "이슈 번호 0 거부"], "fix: 이슈 번호 0 거부"),
            (["issue", "12"], "Closes #12"),
            (["pr", "12", "--what", "0 입력 거부", "--why", "이슈 번호는 1부터 시작",
              "--how", "issue 0 실행 시 종료 코드 2 확인"],
             "## 연결 이슈\nCloses #12\n\n## What\n0 입력 거부\n\n## Why\n"
             "이슈 번호는 1부터 시작\n\n## How\nissue 0 실행 시 종료 코드 2 확인"),
        ]
        for args, expected in cases:
            with self.subTest(args=args):
                result = invoke(*args)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, expected + "\n")
                self.assertEqual(result.stderr, "")

    def test_errors(self):
        cases = [
            (["branch", "a", "bad/ref"], "담당자"),
            (["commit", "docs", "wip"], "제목"),
            (["issue", "0"], "이슈 번호"),
            (["issue", "no-number"], "no-number"),
            (["pr", "1", "--what", "수정", "--why", "오류", "--how", " "], "How"),
            (["pr", "1"], "--what"),
        ]
        for args, hint in cases:
            with self.subTest(args=args):
                result = invoke(*args)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn(hint, result.stderr)
                self.assertNotIn("Traceback", result.stderr)
