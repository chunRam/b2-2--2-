"""같은 저장소의 이슈를 닫는 PR 문구를 만든다."""


def issue_link(number: int) -> str:
    """issue_link(12) -> 'Closes #12'"""
    if type(number) is not int or number < 1:
        raise ValueError("이슈 번호는 1 이상의 정수여야 합니다.")
    return f"Closes #{number}"
