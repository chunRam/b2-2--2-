"""PR에서 검토한 위치, 위험과 개선 제안을 한 문구로 묶는다."""


def review_comment(path: str, line: int, risk: str, suggest: str) -> str:
    """파일을 읽지 않고 저장소 기준 상대 경로와 한 줄 의견의 형식을 검사한다."""
    # 탭과 줄바꿈은 아래의 문자 검사에서 거부하도록 일반 공백만 정리한다.
    path = path.strip(" ")
    if (not path.isprintable() or any(c in path for c in ":\\`")
            or any(part in ("", ".", "..") for part in path.split("/"))):
        raise ValueError("파일 경로는 저장소 기준 상대 경로로 입력하세요.")
    if type(line) is not int or line < 1:
        raise ValueError("줄 번호는 1 이상의 정수여야 합니다.")
    for label, value in (("위험", risk), ("제안", suggest)):
        if not value.strip() or not value.isprintable():
            raise ValueError(f"{label} 항목에 한 줄의 내용을 입력하세요.")
    return f"`{path}:{line}`\n- 위험: {risk.strip()}\n- 제안: {suggest.strip()}"
