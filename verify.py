"""저장된 로컬 Git 실습을 읽고 두 충돌을 임시 파일에서 재현한다."""

from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
EXAMPLES = "docs/examples.md"
# 통합 커밋, 작업 브랜치의 끝, 자체 검토를 반영한 커밋
TASKS = [
    ("333a657", "c3b4f37", "c3b4f37"),
    ("2dcd69f", "7c73430", "91f0aee"),
    ("3361362", "2661333", "e83daa8"),
    ("3f8d70c", "6e46268", "6e46268"),
    ("fef5e1d", "a6b3f91", "a6b3f91"),
    ("a5dc82f", "f569c89", "f569c89"),
]


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True)


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def check_history() -> None:
    previous = "4affe64"
    git("merge-base", "--is-ancestor", TASKS[-1][0], "HEAD")
    for i, (merge, tip, revision) in enumerate(TASKS, 1):
        parents = git("show", "-s", "--format=%P", merge).split()
        expected = [git("rev-parse", ref).strip() for ref in (previous, tip)]
        require(parents == expected, f"L{i} 병합 부모 불일치")
        git("merge-base", "--is-ancestor", revision, tip)
        files = git("diff", "--name-only", revision + "^", revision).splitlines()
        require(any(p.startswith("tests/") or p.startswith("src/") for p in files),
                f"L{i} 반영 파일 누락")
        print(f"L{i}  수정 {revision} → 병합 {merge}")
        previous = merge
    git("diff", "--exit-code", "389388a^", "39b4c94")
    print("revert 전후 파일 내용 일치")


def replay(number: int, merge: str) -> None:
    ours, theirs = git("show", "-s", "--format=%P", merge).split()
    base = git("merge-base", ours, theirs).strip()
    with TemporaryDirectory() as folder:
        for name, ref in (("ours", ours), ("base", base), ("theirs", theirs)):
            Path(folder, name).write_text(git("show", f"{ref}:{EXAMPLES}"), encoding="utf-8")
        result = subprocess.run(
            ["git", "merge-file", "-p", "-L", "HEAD", "-L", "base", "-L", "main",
             "ours", "base", "theirs"],
            cwd=folder, capture_output=True, text=True,
        )
    require(result.returncode == 1, f"충돌 {number} 재현 실패 {result.stderr}")
    saved = (ROOT / f"evidence/conflict-{number}.txt").read_text(encoding="utf-8")
    expected = [s.removeprefix("  ") for s in saved.splitlines()]
    require(result.stdout.splitlines() == expected, f"충돌 {number} 원본 불일치")
    resolved = git("show", f"{merge}:{EXAMPLES}")
    merged_lines = [s for s in expected if s.startswith("- ")]
    require(len(merged_lines) == number + 1 and
            sorted(merged_lines) == sorted(s for s in resolved.splitlines() if s.startswith("- ")),
            f"충돌 {number} 예시 유실")
    print(f"\n충돌 {number} 재현 · {merge}")
    print(result.stdout[result.stdout.index("<<<<<<<"):].strip())
    print(f"해결 후 예시 {len(merged_lines)}개 보존")


def main() -> None:
    check_history()
    replay(1, "7c73430")
    replay(2, "2661333")
    print("\n로컬 이력 확인 완료. GitHub 팀 참여와 승인은 별도 확인 대상입니다.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.CalledProcessError, ValueError) as exc:
        sys.exit(f"검증 실패 ({exc}). 전체 Git 이력이 필요합니다. ZIP에서는 evidence 폴더를 확인하세요.")
