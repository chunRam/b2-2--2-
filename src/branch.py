"""작업자와 주제로 GitHub Flow 브랜치 이름을 만든다."""

import re


def branch_token(value: str, label: str) -> str:
    """브랜치 이름의 각 입력을 소문자와 하이픈으로 정리한다."""
    if "\r" in value or "\n" in value:
        raise ValueError(f"{label}는 한 줄로 입력하세요.")
    token = re.sub(r"\s+", "-", value.strip().lower())
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", token):
        raise ValueError(f"{label}에 영문, 숫자, 공백, 하이픈을 사용하세요.")
    return token


def branch_name(owner: str, topic: str) -> str:
    """branch_name("A", "Add Tests") -> 'feature/a-add-tests'"""
    parts = [branch_token(value, "담당자와 주제") for value in (owner, topic)]
    return "feature/" + "-".join(parts)
