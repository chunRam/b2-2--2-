"""작업자와 주제로 GitHub Flow 브랜치 이름을 만든다."""

import re


def branch_name(owner: str, topic: str) -> str:
    """branch_name("A", "Add Tests") -> 'feature/a-add-tests'"""
    if any(c in owner + topic for c in "\r\n"):
        raise ValueError("담당자와 주제는 한 줄로 입력하세요.")
    parts = []
    for value in (owner, topic):
        token = re.sub(r"\s+", "-", value.strip().lower())
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", token):
            raise ValueError("담당자와 주제에 영문, 숫자, 공백, 하이픈을 사용하세요.")
        parts.append(token)
    return "feature/" + "-".join(parts)
