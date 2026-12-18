# B2-2 · Git 협업 도우미 제출 색인

[저장소](https://github.com/chunRam/codyssey-b2-2-git-collaboration) · [제출 브랜치 main](https://github.com/chunRam/codyssey-b2-2-git-collaboration/tree/main) · [22문항 시연](DEMO.md) · [통합 테스트 27개](evidence/agents/tests.txt) · [통합 그래프](evidence/agents/graph.txt)

**선택 결과물은 Python 유틸 함수 모음이다.** 사용자 소유 저장소에서 Codex가 작업을 조율하고, Atlas와 Bora가 각각 별도 복제본에서 구현·검토했다. 세 이름은 AI 작업 역할이다. 공개 이슈, PR, 검토와 답글은 소유자 `chunRam` 계정으로 게시했다. 에이전트의 Git 커밋 저자 표시는 GitHub 협업자 권한을 뜻하지 않는다.

## GitHub 활동과 보호 설정

2026-12-18에 역할별 2건씩 **작업 PR 6건을 모두 `main`에 병합**했다. 연결한 이슈 6건도 닫혔다. 아래 집계는 세 역할이 맡은 작업 6건을 대상으로 한다. [제출 자료 정리 이슈 #13](https://github.com/chunRam/codyssey-b2-2-git-collaboration/issues/13)와 이를 처리하는 [PR #14](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/14)는 별도로 구분한다.

**병합 조건** — PR 필수, 관리자 우회 금지와 강제 push 금지는 유지했다. 소유자 한 명만 참여해 위 여섯 작업의 병합 시점에 필수 승인 수만 1명에서 0명으로 낮췄고 이후 1명으로 복원했다. GitHub의 독립 계정 승인은 0건이다. 아래의 검토 링크는 AI 에이전트의 의견이다.

| 수행 역할 | 게시 계정 | 이슈 → PR | 검토 의견 | 작성자 답글과 반영 커밋 | main 병합 |
|---|---|---|---|---|---|
| Atlas | chunRam | [#5](https://github.com/chunRam/codyssey-b2-2-git-collaboration/issues/5) → [#9](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/9) | [Bora](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/9#pullrequestreview-6409786788) · [Codex](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/9#pullrequestreview-6409802584) | [답글](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/9#issuecomment-7839325016) · [c226c3b](https://github.com/chunRam/codyssey-b2-2-git-collaboration/commit/c226c3b0db5242dd00f73e59944b8c3b6b40f1b0) 핫픽스 오류 안내 | [24dc479](https://github.com/chunRam/codyssey-b2-2-git-collaboration/commit/24dc479c35a3c5a143cf47415a576a5ce76fa40f) |
| Atlas | chunRam | [#7](https://github.com/chunRam/codyssey-b2-2-git-collaboration/issues/7) → [#11](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/11) | [Bora](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/11#pullrequestreview-6409790727) | [답글](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/11#issuecomment-7839326051) · [1132e96](https://github.com/chunRam/codyssey-b2-2-git-collaboration/commit/1132e96aa92598ddd36c639c1eb2400e09b84c5a) 이전 커밋 ID 저장 | [801ae0b](https://github.com/chunRam/codyssey-b2-2-git-collaboration/commit/801ae0b56a5079f14f1832a2ac28d6878698c174) |
| Bora | chunRam | [#6](https://github.com/chunRam/codyssey-b2-2-git-collaboration/issues/6) → [#10](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/10) | [Atlas](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/10#pullrequestreview-6409788633) · [Codex](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/10#pullrequestreview-6409802740) | [답글](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/10#issuecomment-7839325556) · [4c82032](https://github.com/chunRam/codyssey-b2-2-git-collaboration/commit/4c82032f88d73d86c724d8e9ff82a157d4fa0ab4) 경로 양끝 제어 문자 거부 | [65c8b09](https://github.com/chunRam/codyssey-b2-2-git-collaboration/commit/65c8b097cd69e0f2a79b71bd4fdaac424806e299) |
| Bora | chunRam | [#8](https://github.com/chunRam/codyssey-b2-2-git-collaboration/issues/8) → [#12](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/12) | [Atlas](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/12#pullrequestreview-6409794464) | [답글](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/12#issuecomment-7839326660) · [f368bfa](https://github.com/chunRam/codyssey-b2-2-git-collaboration/commit/f368bfa0ff67cfbedb5d478911d1c8449d478f70) 복원할 stash 선택 | [0963f21](https://github.com/chunRam/codyssey-b2-2-git-collaboration/commit/0963f21e8fc7d38286e739045c4e796c17aceb91) |
| Codex | chunRam | [#1](https://github.com/chunRam/codyssey-b2-2-git-collaboration/issues/1) → [#3](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/3) | [Atlas](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/3#pullrequestreview-6409778411) | [답글](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/3#issuecomment-7839324089) · [1856755](https://github.com/chunRam/codyssey-b2-2-git-collaboration/commit/1856755a311338885e149fccc4f1fcb9e965bba3) 커밋 전후 검사 분리 | [ba2ba08](https://github.com/chunRam/codyssey-b2-2-git-collaboration/commit/ba2ba083be3be89828fa140d743241ec5af5612e) |
| Codex | chunRam | [#2](https://github.com/chunRam/codyssey-b2-2-git-collaboration/issues/2) → [#4](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/4) | [Bora](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/4#pullrequestreview-6409778564) | [답글](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/4#issuecomment-7839342324) · [bcaf7d8](https://github.com/chunRam/codyssey-b2-2-git-collaboration/commit/bcaf7d8f067ecf6065a9abdaa84679b80ba81100) 계정과 역할 집계 분리 | [68a5257](https://github.com/chunRam/codyssey-b2-2-git-collaboration/commit/68a525718666bf8d5725a59fec450311e6fe8fcd) |

작업 PR 6건의 병합 커밋만 다시 확인하려면 `git log --first-parent --oneline f5fc580..68a5257`을 실행한다. 제출 정리 PR #14의 검토와 병합은 해당 PR에서 확인한다.

### 역할별 기여

| 역할 | 결과물과 사용 예시 | 검토한 PR | 반영한 PR | 복구 기록 |
|---|---|---|---|---|
| Atlas | [긴급 브랜치](src/hotfix.py) · `python3 -m src hotfix 42 "Reject Zero"` | #3, #10, #12 | #9, #11 | [amend, reset](docs/agents/atlas.md) |
| Bora | [리뷰 생성](src/review.py) · `python3 -m src review src/issue.py 6 --risk "잘못된 번호" --suggest "타입 검사"` | #4, #9, #11 | #10, #12 | [revert, stash](docs/agents/bora.md) |
| Codex | [활동 집계](src/activity.py) · `python3 -m src.activity` | #9, #10 | #3, #4 | [stash 복원과 검사](evidence/agents/codex.txt) |

- **1 · 구성** — [협업자 설정](https://github.com/chunRam/codyssey-b2-2-git-collaboration/settings/access)에서 확인한 GitHub 계정은 소유자 1명이다. AI 역할을 독립 계정으로 계산하지 않았다.
- **2 · main 보호** — [실제 설정 화면](evidence/github-main.jpg) · [API 응답](evidence/github-main.json). `f5fc580`에서 보호를 켰다. 현재 PR과 승인 1명 이상이 필요하고 관리자 우회와 강제 push를 금지한다. 새 변경을 올리면 기존 승인이 취소된다.
- **3~5 · 추적** — [GitHub 조회 기록](evidence/github-prs.json)은 PR·리뷰 원본에 브랜치와 검토 서명을 근거로 `role`을 덧붙인 시점별 기록이다. `python3 -m src.activity`는 이 파일을 읽는다. 보호 복원 후 조회한 `decision`과 실제 병합 상태는 구분한다. 병합은 `state`, `mergedAt`, `mergeCommit`으로 확인한다. 에이전트 검토 의견 8건은 모두 `COMMENTED`다. 독립 계정의 리뷰나 승인으로 집계하지 않았다.
- **6~8 · 공동 실습** — [실제 충돌 2건](docs/conflict-resolution.md) · [복구 4종](docs/troubleshooting-log.md) · [역할별 협업 절차](docs/CONTRIBUTING.md). 초기 실습의 L1~L6과 별도로 진행했다.
- **19 · 긴급 수정** — [핫픽스 절차](docs/CONTRIBUTING.md#긴급-수정용-브랜치)에서 `hotfix/<이슈번호>-<주제>`와 검증·승인·배포 순서를 확인한다.

## 초기 1인 실습 자료

`feature/b2-2-solo`의 L1~L6은 한 사람이 세 역할로 나눠 별도 실습 저장소에서 병합한 작업이다. 아래의 초안 번호와 자체 검토는 위 GitHub 실적에 포함하지 않는다.

| 역할 | 결과물 | 이슈 초안 → PR 초안 | 검토한 작업 | 본인 작업의 수정 커밋 |
|---|---|---|---|---|
| A | [브랜치](src/branch.py) · [명령줄](src/__main__.py) | [L1](docs/tasks.md#issue1) → [브랜치](docs/tasks.md#pr1) · [L4](docs/tasks.md#issue4) → [통합](docs/tasks.md#pr4) | [L3](docs/tasks.md#review3) · [L6](docs/tasks.md#review6) | `c3b4f37`, `6e46268` |
| B | [제목](src/commit.py) · [PR 본문](src/pr.py) | [L2](docs/tasks.md#issue2) → [제목](docs/tasks.md#pr2) · [L5](docs/tasks.md#issue5) → [본문](docs/tasks.md#pr5) | [L1](docs/tasks.md#review1) · [L4](docs/tasks.md#review4) | `91f0aee`, `a6b3f91` |
| C | [이슈](src/issue.py) · [통합 테스트](tests/test_cli.py) | [L3](docs/tasks.md#issue3) → [이슈](docs/tasks.md#pr3) · [L6](docs/tasks.md#issue6) → [테스트](docs/tasks.md#pr6) | [L2](docs/tasks.md#review2) · [L5](docs/tasks.md#review5) | `e83daa8`, `f569c89` |

### 초기 증빙 및 문서 바로가기

| 확인할 것 | 열어 볼 자료 |
|---|---|
| 실행과 결과 | [README](README.md) · [입출력 예시](docs/examples.md) · [테스트 실행 결과](evidence/tests.txt) |
| 팀 규칙 | [협업 가이드](docs/CONTRIBUTING.md)에서 브랜치, 커밋, PR과 리뷰 기준을 정한다. · [이슈 양식](.github/ISSUE_TEMPLATE/task.md) · [PR 양식](.github/pull_request_template.md) |
| main 보호 원리 | [1인 역할 시연](practice.py) · [임시 원격의 판정 결과](evidence/protection.txt) |
| Git 이력 | [여섯 번째 병합 직후의 그래프](evidence/graph.txt) · [검증 프로그램](verify.py) |
| 비자명 충돌 2건 | [충돌 기록](docs/conflict-resolution.md)에서 양쪽 변경과 보존 이유, 검증 결과를 비교한다. · [첫 번째](evidence/conflict-1.txt) · [두 번째](evidence/conflict-2.txt) |
| 복구 실습 4종 | [복구 기록](docs/troubleshooting-log.md)에서 공유 여부에 따라 명령을 선택하고 [전후 출력](evidence/git-actions.txt)을 확인한다. |
| 종류별 절차와 증빙 | [amend](docs/troubleshooting-log.md#amend) · [reset](docs/troubleshooting-log.md#reset) · [revert](docs/troubleshooting-log.md#revert) · [stash](docs/troubleshooting-log.md#stash) |
| 보너스 | [squash 전후](docs/troubleshooting-log.md) · [개인 소유자 지정](.github/CODEOWNERS) |
| 평가 준비 | [22문항별 시연 순서와 답변](DEMO.md) |
