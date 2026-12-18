# 작업별 사용 예시

저장소 최상위에서 실행합니다. 아래 명령은 문구를 출력하며 GitHub에 게시하지 않습니다.

- 긴급 수정 브랜치 — `python3 -m src hotfix 42 "Reject Zero"` → `hotfix/42-reject-zero`
- 리뷰 의견 — `python3 -m src review src/issue.py 6 --risk "True가 1처럼 처리됩니다" --suggest "정수 타입도 검사하세요"`
- 브랜치 이름 — `python3 -m src branch A "Add Tests"` → `feature/a-add-tests`
- 커밋 제목 — `python3 -m src commit fix "이슈 번호 0 거부"` → `fix: 이슈 번호 0 거부`
- 이슈 연결 — `python3 -m src issue 12` → `Closes #12`

리뷰 명령의 True 문제는 초기 실습에서 이미 수정한 사례다. 도구는 위치 형식만 검사하므로 게시 전에는 검토할 커밋의 파일과 줄 번호를 확인한다.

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

<a id="review-example"></a>
## 리뷰를 반영한 PR 예시

[L5의 수정](tasks.md#review5)을 PR로 작성한다고 가정한다. 이슈 43번과 아래 대화는 설명용이다.

```markdown
## 연결 이슈
Closes #43

## What
src/pr.py에서 What, Why, How의 공백을 제거하고 빈 항목의 이름을 오류에 표시한다.

## Why
--how에 공백만 넣어도 검증 방법이 비어 있는 PR 본문이 만들어졌다.

## How
python3 -m unittest tests.test_pr -v로 형식과 세 필드의 빈 값 검사를 확인했다.
python3 -m src pr 43 --what 수정 --why 오류 --how " " 실행 시
표준 출력은 비어 있고 표준 오류에 "How 항목을 입력하세요."가 나온다. 종료 코드는 2다.
```

1. 리뷰어가 “공백만 넣은 경우에도 오류에서 필드 이름을 알 수 있나요?”라고 묻는다.
2. 작성자가 “How를 공백으로 실행해 오류 문구를 확인했습니다”라고 답하고 [수정 커밋](https://github.com/chunRam/codyssey-b2-2-git-collaboration/commit/a6b3f91e47d67115a3c1cedc98f1dc4567e27df2)을 연결한다.
3. 리뷰어가 다시 확인하고 승인한다. PR이 기본 브랜치인 `main`에 병합되면 이슈 43번이 자동으로 닫힌다. 이슈의 종료 기록에서 원래 PR로 돌아가 논의와 수정 내용을 확인한다.
