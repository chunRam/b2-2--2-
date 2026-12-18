"""팀 컨벤션에 맞춘 커밋 제목을 만든다."""

KINDS = ("feat", "fix", "docs", "test", "refactor", "chore")


def commit_title(kind: str, subject: str) -> str:
    """commit_title("fix", "이슈 번호 0 거부") -> 'fix: 이슈 번호 0 거부'"""
    if kind not in KINDS:
        raise ValueError("변경 유형은 " + ", ".join(KINDS) + " 중 하나여야 합니다.")
    if not subject.strip() or "\n" in subject or "\r" in subject:
        raise ValueError("제목은 내용이 있는 한 줄로 입력하세요.")
    vague = {"update", "fix", "temp", "wip", "final", "bug fix", "edit file"}
    if " ".join(subject.casefold().split()) in vague:
        raise ValueError("무엇을 바꿨는지 제목에 적어 주세요.")
    return f"{kind}: {subject.strip()}"
