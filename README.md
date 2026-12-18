# B2-2 · Git 협업 도우미

브랜치 이름, 커밋 제목, 이슈 연결 문구와 PR 본문을 터미널에서 만든다. 입력을 검사하고 복사할 문구를 출력한다. 명령을 실행해도 GitHub에 글이 올라가거나 브랜치가 생성되지 않는다.

[제출 색인](SUBMISSION.md) · [제출 브랜치 main](https://github.com/chunRam/codyssey-b2-2-git-collaboration/tree/main) · [병합한 PR 목록](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pulls?q=is%3Apr+is%3Amerged)

사용자 소유의 GitHub 계정 한 개로 Codex, Atlas, Bora가 여섯 작업을 게시했다. 작업 PR 6건은 모두 `main`에 병합했다. 병합 시 필수 승인 수를 일시적으로 0명으로 낮췄고, 병합 후 1명으로 복원했다. 에이전트 검토와 GitHub 승인 기록은 [제출 색인](SUBMISSION.md)에 구분해 적었다.

### 통합 실행 예시

```bash
python3 -m src hotfix 42 "Reject Zero"
python3 -m src review src/issue.py 6 --risk "잘못된 번호" --suggest "타입 검사"
python3 -m src.activity
```

첫 명령은 `hotfix/42-reject-zero`를 출력한다. 두 번째는 위치와 검토 의견을 만들며 경로와 줄 번호의 형식만 확인한다. 마지막은 저장된 GitHub 기록에서 역할별 검토 수와 승인·병합 수를 구분한다.

## 실행 방법

Python 3.10 이상과 Git을 사용한다. 추가 패키지는 없다. 터미널에서 이 README가 있는 폴더로 이동한 뒤 실행한다.

```bash
python3 -m src branch A "Add Tests"
python3 -m src commit fix "이슈 번호 0 거부"
python3 -m src issue 12
python3 -m src pr 12 --what "0 입력 거부" --why "이슈 번호는 1부터 시작" --how "issue 0 실행 시 종료 코드 2 확인"
```

처음 세 명령은 각각 `feature/a-add-tests`, `fix: 이슈 번호 0 거부`, `Closes #12`를 출력한다. 마지막 명령은 [복사 가능한 PR 본문](docs/examples.md)을 만든다. `python3 -m src --help`로 하위 명령을 확인한다.

## 자동 검증과 시연

[통합 테스트 27개](evidence/agents/tests.txt) · [통합 그래프](evidence/agents/graph.txt) · [교차 리뷰와 수정 내역](SUBMISSION.md)

```bash
python3 -m unittest discover -v
python3 verify.py
python3 practice.py
git log --oneline --graph --all
```

1. 전체 테스트가 통과하면 마지막에 `OK`가 나온다. 오류 시연은 `python3 -m src issue 0`을 실행하고 바로 `echo $?`로 종료 코드 2를 확인한다.
2. 검증 프로그램은 초기 1인 실습의 로컬 병합 6건, revert 전후 파일 일치와 충돌 2건을 확인한다. 임시 파일에서 충돌을 다시 만들고 마커와 해결 결과를 비교한다.
3. macOS 또는 Linux에서 `python3 practice.py`로 [보호 규칙 시연](evidence/protection.txt)을 실행한다. 임시 로컬 Git 원격에서 직접 push, 승인 누락, 자기 승인, 검토 뒤 변경을 각각 거부하고 역할별 병합 여섯 건을 재생한다. 끝나면 임시 폴더가 지워진다.
4. Git 이력이 없는 ZIP에서는 첫 번째 명령만 실행하고 [저장된 그래프](evidence/graph.txt)와 [충돌 기록](docs/conflict-resolution.md)을 연다.

## 평가 문항별 바로가기

| 문항 | 자료 |
|---|---|
| 1~5 · 팀, 이슈, PR, 리뷰 | [GitHub 활동과 보호 설정](SUBMISSION.md#github-활동과-보호-설정) · [작업 6건과 자체 검토](docs/tasks.md) |
| 6~8 · 충돌, 복구, 문서 | [충돌 해결](docs/conflict-resolution.md) · [복구 4종](docs/troubleshooting-log.md) · [협업 규칙](docs/CONTRIBUTING.md) |
| 9~13 · 작업 방식 | [실행 예시](docs/examples.md) · [PR 양식](.github/pull_request_template.md) |
| 14~22 · 개념과 상황 대응 | [전체 22문항 시연 및 답변](DEMO.md) · [실습 출력](evidence/git-actions.txt) |

---

← [B2-1 콘솔 가계부](https://github.com/chunRam/Codyssey-B2-1-budget-app)　·　[전체 미션](https://github.com/chunRam/codyssey)　·　[B3-1 클라우드 웹 배포](https://github.com/chunRam/codyssey-b3-1-cloud-deployment) →
