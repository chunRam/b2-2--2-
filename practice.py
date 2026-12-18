"""macOS/Linux에서 임시 Git 원격으로 main 보호 규칙을 시연한다."""

from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

from verify import ROOT, TASKS, git, require


def practice(folder: Path) -> None:
    # Source and receiver are disposable. No push is issued from the user's checkout.
    source = folder / "source.git"
    server = folder / "training.git"
    subprocess.run(["git", "clone", "--bare", "-q", "--no-local", str(ROOT), str(source)],
                   check=True)
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(server)], check=True)
    hooks = server / "lab-hooks"
    hooks.mkdir()
    subprocess.run(["git", "-C", str(server), "config", "core.hooksPath", str(hooks)],
                   check=True)
    review = server / "lab-review"

    def push(ref: str, rejection: str = "") -> None:
        sha = git("rev-parse", ref).strip()
        result = subprocess.run(
            ["git", "-C", str(source), "push", "-q", str(server), f"{sha}:refs/heads/main"],
            text=True, capture_output=True,
        )
        if rejection:
            require(result.returncode != 0 and f"LAB-DENY {rejection}" in result.stderr,
                    f"{rejection} 거부 검증 실패 {result.stderr}")
        else:
            require(result.returncode == 0, result.stderr)

    push("4affe64")
    hook = hooks / "pre-receive"
    shutil.copyfile(ROOT / "tools/pre-receive", hook)
    hook.chmod(0o700)
    print("1인 역할 실습 · 임시 Git 원격 · GitHub 연결 없음")
    merge, tip, _ = TASKS[0]
    push(tip, "direct-push")
    print("거부 확인 · main에 일반 커밋 직접 push")
    push(merge, "missing-approval")
    print("거부 확인 · 승인 없이 병합")
    review.write_text(f"{git('rev-parse', tip).strip()} A A\n")
    push(merge, "self-approval")
    print("거부 확인 · 작성 역할 A의 자기 승인")
    review.write_text(f"{git('rev-parse', tip + '^').strip()} A B\n")
    push(merge, "changed-tip")
    print("거부 확인 · 검토 뒤 변경된 커밋")

    for i, (merge, tip, _) in enumerate(TASKS, 1):
        author, reviewer = (("A", "B"), ("B", "C"), ("C", "A"))[(i - 1) % 3]
        review.write_text(f"{git('rev-parse', tip).strip()} {author} {reviewer}\n")
        push(merge)
        review.unlink()
        print(f"허용 L{i} · 작성 {author} / 검토 {reviewer} · 병합 {merge}")
    current = subprocess.check_output(["git", "-C", str(server), "rev-parse", "main"], text=True)
    require(current == git("rev-parse", TASKS[-1][0]), "마지막 병합 불일치")


if __name__ == "__main__":
    try:
        with TemporaryDirectory() as temp:
            practice(Path(temp))
        print("시연 완료 · 임시 저장소 삭제")
    except (OSError, subprocess.CalledProcessError, ValueError) as exc:
        sys.exit(f"시연 실패 ({exc}). Git 이력이 포함된 실습 브랜치에서 실행하세요.")
