# B2-2 제출물 인덱스 · 1인 실습

**실습명** Git 협업 도우미 · **참여자** 1명 · **역할** A, B, C · **선택 결과물** Python 유틸 함수 모음

## GitHub 활동과 보호 설정

[개인 저장소 · chunRam/codyssey-b2-2-git-collaboration](https://github.com/chunRam/codyssey-b2-2-git-collaboration) · 2026-12-18 확인

| 작성자 | 이슈 | PR과 본문 연결 | 상태 | 리뷰 의견 → 답글·수정 → 승인 |
|---|---|---|---|---|
| chunRam | [#1 긴급 수정과 PR 검토](https://github.com/chunRam/codyssey-b2-2-git-collaboration/issues/1) | [#3](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/3) · `Closes #1` | 열림 · 승인 필요 | 아직 없음 |
| chunRam | [#2 제출 증빙 정리](https://github.com/chunRam/codyssey-b2-2-git-collaboration/issues/2) | [#4](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/4) · `Closes #2` | 열림 · 승인 필요 | 아직 없음 |

- **1 · 팀 구성** — [협업자 설정](https://github.com/chunRam/codyssey-b2-2-git-collaboration/settings/access) 조회 결과 소유자 `chunRam` 1명이다. 팀 구성 요건은 3~5명이다.
- **2 · main 보호** — [GitHub 설정 화면 캡처](evidence/github-main.jpg) · [API 응답](evidence/github-main.json) · [관리자용 설정](https://github.com/chunRam/codyssey-b2-2-git-collaboration/settings/branch_protection_rules/88062144). `main`에 PR 및 승인 1명 이상을 요구하고 관리자 우회와 강제 push를 막았다. 새 변경이 올라오면 기존 승인이 취소된다. 보호 적용 전 `f5fc580`까지의 이력에는 이 규칙이 적용되지 않았다.
- **3 · 이슈 연결** — [GitHub 조회 결과](evidence/github-prs.json)에서 두 PR의 종료 대상 이슈를 확인했다. 이슈는 병합 전까지 열려 있다.
- **4~5 · 기여와 리뷰** — PR 개설 2건, 병합 0건, 타인 PR 리뷰 0건, 받은 리뷰 반영 0건이다. 두 PR 모두 `REVIEW_REQUIRED` 상태다.
- **19 · 긴급 수정** — [PR #3의 핫픽스 규칙](https://github.com/chunRam/codyssey-b2-2-git-collaboration/blob/513348e4afc7b0c9e3444dfd7a0db9ca0aa8daba/docs/CONTRIBUTING.md#긴급-수정용-브랜치)에서 `hotfix/<이슈번호>-<주제>`와 승인·배포 순서를 확인할 수 있다.

## 로컬 실습 역할별 작업 색인

`feature/b2-2-solo`의 L1~L6은 한 사람이 세 역할로 나눠 별도 실습 저장소에서 병합한 작업이다. 아래의 초안 번호와 자체 검토는 위 GitHub 실적에 포함하지 않는다.

| 역할 | 결과물 | 이슈 초안 → PR 초안 | 검토한 작업 | 본인 작업의 수정 커밋 |
|---|---|---|---|---|
| A | [브랜치](src/branch.py) · [명령줄](src/__main__.py) | [L1](docs/tasks.md#issue1) → [브랜치](docs/tasks.md#pr1) · [L4](docs/tasks.md#issue4) → [통합](docs/tasks.md#pr4) | [L3](docs/tasks.md#review3) · [L6](docs/tasks.md#review6) | `c3b4f37`, `6e46268` |
| B | [제목](src/commit.py) · [PR 본문](src/pr.py) | [L2](docs/tasks.md#issue2) → [제목](docs/tasks.md#pr2) · [L5](docs/tasks.md#issue5) → [본문](docs/tasks.md#pr5) | [L1](docs/tasks.md#review1) · [L4](docs/tasks.md#review4) | `91f0aee`, `a6b3f91` |
| C | [이슈](src/issue.py) · [통합 테스트](tests/test_cli.py) | [L3](docs/tasks.md#issue3) → [이슈](docs/tasks.md#pr3) · [L6](docs/tasks.md#issue6) → [테스트](docs/tasks.md#pr6) | [L2](docs/tasks.md#review2) · [L5](docs/tasks.md#review5) | `e83daa8`, `f569c89` |

## 협업 문서와 증빙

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

## 실제 팀으로 전환할 때

- [ ] 팀원 3~5명이 참여한 저장소 URL과 권한을 확인하고, main 보호가 계속 적용되는지 확인한다. CODEOWNERS에서 실제 리뷰어를 지정하고 리뷰 요청을 확인한다.
- [ ] 각자 맡은 작업을 GitHub 이슈로 열고 PR 본문에 해당 번호를 연결한다. 위 초안과는 별도로 실제 작성자별 Issue·PR·리뷰 URL을 여기에 기입한다.
- [ ] 한 사람당 결과물 커밋 1건 이상, 병합된 본인 PR 2건 이상, 타인 PR 리뷰 2건 이상, 본인 PR의 리뷰 반영 1회 이상을 확인한다. 각 PR의 구체적인 검토 의견과 응답을 연결한다.
- [ ] 팀이 수행한 충돌 해결 2건 이상과 복구 4종을 기록한다. 전원이 복구 기록에 적어도 한 번 참여하고 협업 가이드도 분담한다. 팀 저장소의 최종 그래프로 증빙을 갱신한다.
