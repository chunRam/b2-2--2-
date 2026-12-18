"""이슈와 검증 결과가 포함된 PR 본문을 만든다."""

from .issue import issue_link


def pr_body(number: int, what: str, why: str, how: str) -> str:
    """PR 양식의 순서대로 작성한 Markdown을 반환한다."""
    sections = [("What", what), ("Why", why), ("How", how)]
    blocks = ["## 연결 이슈\n" + issue_link(number)]
    for title, value in sections:
        if not value.strip():
            raise ValueError(f"{title} 항목을 입력하세요.")
        blocks.append(f"## {title}\n{value.strip()}")
    return "\n\n".join(blocks)
