# 역할별 작업과 자체 검토

한 명이 세 역할을 맡았다. L1~L6은 로컬 작업 번호다. 아래 이슈와 PR은 연습용 초안이며 GitHub에 등록되지 않았다. 검토 의견과 응답은 수정 전후 차이를 바탕으로 정리했다. 실제 제3자의 승인으로 집계하지 않는다.

테스트 명령은 최종 상태에서 실행한다. 커밋별 변경은 `git show <커밋ID>`로 열 수 있다.

<a id="issue1"></a>
## L1 · 브랜치 이름

**이슈 초안** · A 담당 · `feature/a-branch`

매번 다른 브랜치 이름을 통일한다. 담당자와 주제를 소문자로 바꾸고 공백을 하이픈으로 잇는다. [대상 파일](../src/branch.py)에서 확인한다.

<a id="pr1"></a>
### L1 병합 요청 초안

- 연결 예시 — `Closes #1` (실제 등록 시 발급된 번호 사용)
- What — 담당자와 주제를 소문자로 바꾸고 공백을 하이픈으로 잇는다.
- Why — 매번 다른 브랜치 이름을 통일한다.
- How — A와 Add Tests가 feature/a-add-tests가 되는지 확인했다. 재검증 명령은 `python3 -m unittest tests.test_branch -v`다.

<a id="review1"></a>
### L1 자체 검토와 반영

- 검토 역할 B · `src/branch.py` — 줄바꿈도 공백으로 처리하면 두 줄을 붙여 넣은 실수를 발견하기 어렵다.
- 작성 역할 A — 줄바꿈을 거부하고 여러 줄 입력 테스트를 추가했다.
- 수정 `c3b4f37` · 로컬 병합 `333a657` · [실제 이력](../evidence/graph.txt)

<a id="issue2"></a>
## L2 · 커밋 제목

**이슈 초안** · B 담당 · `feature/b-commit`

변경 대상을 알 수 없는 제목을 줄인다. 유형과 제목의 유효성을 검사한다. [대상 파일](../src/commit.py)에서 확인한다.

<a id="pr2"></a>
### L2 병합 요청 초안

- 연결 예시 — `Closes #2` (실제 등록 시 발급된 번호 사용)
- What — 유형과 제목의 유효성을 검사한다.
- Why — 변경 대상을 알 수 없는 제목을 줄인다.
- How — 허용된 유형의 한 줄 제목은 통과하고 모호한 제목은 거부했다. 재검증 명령은 `python3 -m unittest tests.test_commit -v`다.

<a id="review2"></a>
### L2 자체 검토와 반영

- 검토 역할 C · `src/commit.py` — 대문자 UPDATE나 중간 공백이 여러 개인 bug fix도 걸러야 한다.
- 작성 역할 B — 대소문자와 연속 공백을 정규화한 뒤 금지 예시와 비교했다.
- 수정 `91f0aee` · 로컬 병합 `2dcd69f` · [실제 이력](../evidence/graph.txt)

<a id="issue3"></a>
## L3 · 이슈 연결

**이슈 초안** · C 담당 · `feature/c-issue`

입력한 번호를 GitHub가 인식하는 문구로 만든다. 양의 정수로 연결 문구를 작성한다. [대상 파일](../src/issue.py)에서 확인한다.

<a id="pr3"></a>
### L3 병합 요청 초안

- 연결 예시 — `Closes #3` (실제 등록 시 발급된 번호 사용)
- What — 양의 정수로 연결 문구를 작성한다.
- Why — 입력한 번호를 GitHub가 인식하는 문구로 만든다.
- How — 12는 Closes #12로 변환하고 0, 음수와 잘못된 타입은 거부했다. 재검증 명령은 `python3 -m unittest tests.test_issue -v`다.

<a id="review3"></a>
### L3 자체 검토와 반영

- 검토 역할 A · `src/issue.py` — Python에서 True도 1처럼 비교된다. 참 거짓 값이 이슈 번호가 되어서는 안 된다.
- 작성 역할 C — 정수 타입을 확인하고 True, 실수와 문자열의 거부를 테스트했다.
- 수정 `e83daa8` · 로컬 병합 `3361362` · [실제 이력](../evidence/graph.txt)

<a id="issue4"></a>
## L4 · 명령줄 통합

**이슈 초안** · A 담당 · `feature/a-cli`

함수를 직접 호출하지 않아도 같은 결과를 얻는다. branch, commit, issue 하위 명령을 연결한다. [대상 파일](../src/__main__.py)에서 확인한다.

<a id="pr4"></a>
### L4 병합 요청 초안

- 연결 예시 — `Closes #4` (실제 등록 시 발급된 번호 사용)
- What — branch, commit, issue 하위 명령을 연결한다.
- Why — 함수를 직접 호출하지 않아도 같은 결과를 얻는다.
- How — issue 0에서 잘못된 번호라는 안내와 종료 코드 2를 확인했다. 재검증 명령은 `python3 -m unittest tests.test_cli -v`다.

<a id="review4"></a>
### L4 자체 검토와 반영

- 검토 역할 B · `src/__main__.py` — issue 0이 예외 추적 내용을 터미널에 그대로 보여준다.
- 작성 역할 A — 입력 오류를 argparse가 처리하도록 바꿨다.
- 수정 `6e46268` · 로컬 병합 `3f8d70c` · [실제 이력](../evidence/graph.txt)

<a id="issue5"></a>
## L5 · PR 본문

**이슈 초안** · B 담당 · `feature/b-pr`

검증 방법이 비어 있는 PR을 줄인다. 이슈 연결, What, Why, How를 Markdown으로 출력한다. [대상 파일](../src/pr.py)에서 확인한다.

<a id="pr5"></a>
### L5 병합 요청 초안

- 연결 예시 — `Closes #5` (실제 등록 시 발급된 번호 사용)
- What — 이슈 연결, What, Why, How를 Markdown으로 출력한다.
- Why — 검증 방법이 비어 있는 PR을 줄인다.
- How — 공백뿐인 세 필드를 차례로 넣어서 해당 항목 이름이 나오는지 확인했다. 재검증 명령은 `python3 -m unittest tests.test_pr -v`다.

<a id="review5"></a>
### L5 자체 검토와 반영

- 검토 역할 C · `src/pr.py` — 필수 옵션이 있어도 --how에 공백만 넣으면 빈 항목이 만들어진다.
- 작성 역할 B — 각 항목의 공백을 제거한 뒤 비었으면 중단하고 항목명을 알려 준다.
- 수정 `a6b3f91` · 로컬 병합 `fef5e1d` · [실제 이력](../evidence/graph.txt)

<a id="issue6"></a>
## L6 · 통합 테스트

**이슈 초안** · C 담당 · `feature/c-integration`

사용자가 보는 결과까지 자동으로 검증한다. 별도 프로세스로 명령 네 개를 실행한다. [대상 파일](../tests/test_cli.py)에서 확인한다.

<a id="pr6"></a>
### L6 병합 요청 초안

- 연결 예시 — `Closes #6` (실제 등록 시 발급된 번호 사용)
- What — 별도 프로세스로 명령 네 개를 실행한다.
- Why — 사용자가 보는 결과까지 자동으로 검증한다.
- How — 정상 4가지와 오류 6가지 입력의 종료 코드와 출력을 확인했다. 재검증 명령은 `python3 -m unittest tests.test_cli -v`다.

<a id="review6"></a>
### L6 자체 검토와 반영

- 검토 역할 A · `tests/test_cli.py` — 결과 문자열만 보면 실패 때 표준 출력이 섞이거나 예외가 노출되는 문제를 놓친다.
- 작성 역할 C — 잘못된 인수, 공백, 범위 오류를 넣고 출력 채널과 종료 코드를 검사했다.
- 수정 `f569c89` · 로컬 병합 `a5dc82f` · [실제 이력](../evidence/graph.txt)
