"""긴급 수정용 브랜치 이름을 만든다."""

from .branch import branch_token


def hotfix_name(number: int, topic: str) -> str:
    """hotfix_name(42, "Reject Zero") -> 'hotfix/42-reject-zero'"""
    if type(number) is not int or number < 1:
        raise ValueError("이슈 번호는 1 이상의 정수여야 합니다.")
    suffix = branch_token(topic, "긴급 수정 주제")
    return f"hotfix/{number}-{suffix}"
