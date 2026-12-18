# 작업별 사용 예시

저장소 최상위에서 실행합니다. 아래 명령은 문구를 출력하며 GitHub에 게시하지 않습니다.

- 긴급 수정 브랜치 — `python3 -m src hotfix 42 "Reject Zero"` → `hotfix/42-reject-zero`
- 리뷰 의견 — `python3 -m src review src/issue.py 6 --risk "True가 1처럼 처리됩니다" --suggest "정수 타입도 검사하세요"`
- 브랜치 이름 — `python3 -m src branch A "Add Tests"` → `feature/a-add-tests`
- 커밋 제목 — `python3 -m src commit fix "이슈 번호 0 거부"` → `fix: 이슈 번호 0 거부`
- 이슈 연결 — `python3 -m src issue 12` → `Closes #12`

## PR 본문

```bash
python3 -m src pr 12 --what '0 입력 거부' --why '이슈 번호는 1부터 시작' --how 'issue 0 실행 시 종료 코드 2 확인'
```

```markdown
## 연결 이슈
Closes #12

## What
0 입력 거부

## Why
이슈 번호는 1부터 시작

## How
issue 0 실행 시 종료 코드 2 확인
```

번호 12는 예시입니다. 실제 PR에서는 해당 저장소의 Issue 번호를 사용하세요.
