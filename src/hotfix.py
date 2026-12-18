"""긴급 수정용 브랜치 이름을 만든다."""

from .branch import branch_name


def hotfix_name(number: int, topic: str) -> str:
    """hotfix_name(42, "Reject Zero") -> 'hotfix/42-reject-zero'"""
    if type(number) is not int or number < 1:
        raise ValueError("이슈 번호는 1 이상의 정수여야 합니다.")
    # 일반 브랜치와 주제 정규화 및 허용 문자 규칙을 공유한다.
    suffix = branch_name(str(number), topic).removeprefix("feature/")
    return f"hotfix/{suffix}"
