# B2-2 제출물 인덱스 · 1인 실습

**실습명** Git 협업 도우미 · **참여자** 1명 · **역할** A, B, C · **선택 결과물** Python 유틸 함수 모음

[기존 개인 저장소](https://github.com/chunRam/codyssey-b2-2-git-collaboration)에서 출발해 로컬 `feature/b2-2-solo`에 구현했다. 개발 중에는 분리된 실습 저장소의 main을 통합 기준으로 사용했다. 아래 링크는 로컬 작업 문서로 이동한다. 한 명이 모든 역할을 맡았으며 GitHub에 게시한 이슈, PR, 팀원 리뷰, 승인 기록은 없다.

## 역할별 작업 색인

| 역할 | 결과물 | 이슈 초안 → PR 초안 | 검토한 작업 | 본인 작업의 수정 커밋 |
|---|---|---|---|---|
| A | [브랜치](src/branch.py) · [명령줄](src/__main__.py) | [L1](docs/tasks.md#issue1) → [브랜치](docs/tasks.md#pr1) · [L4](docs/tasks.md#issue4) → [통합](docs/tasks.md#pr4) | [L3](docs/tasks.md#review3) · [L6](docs/tasks.md#review6) | `c3b4f37`, `6e46268` |
| B | [제목](src/commit.py) · [PR 본문](src/pr.py) | [L2](docs/tasks.md#issue2) → [제목](docs/tasks.md#pr2) · [L5](docs/tasks.md#issue5) → [본문](docs/tasks.md#pr5) | [L1](docs/tasks.md#review1) · [L4](docs/tasks.md#review4) | `91f0aee`, `a6b3f91` |
| C | [이슈](src/issue.py) · [통합 테스트](tests/test_cli.py) | [L3](docs/tasks.md#issue3) → [이슈](docs/tasks.md#pr3) · [L6](docs/tasks.md#issue6) → [테스트](docs/tasks.md#pr6) | [L2](docs/tasks.md#review2) · [L5](docs/tasks.md#review5) | `e83daa8`, `f569c89` |

## 협업 문서와 증빙

| 확인할 것 | 열어 볼 자료 |
|---|---|
| 실행과 결과 | [README](README.md) · [입출력 예시](docs/examples.md) · [테스트 실행 결과](evidence/tests.txt) |
| 팀 규칙 | [협업 가이드](docs/CONTRIBUTING.md) · [이슈 양식](.github/ISSUE_TEMPLATE/task.md) · [PR 양식](.github/pull_request_template.md) |
| main 보호 원리 | [1인 역할 시연](practice.py) · [임시 원격의 판정 결과](evidence/protection.txt) |
| Git 이력 | [여섯 번째 병합 직후의 그래프](evidence/graph.txt) · [검증 프로그램](verify.py) |
| 비자명 충돌 2건 | [해결 과정](docs/conflict-resolution.md) · [첫 번째](evidence/conflict-1.txt) · [두 번째](evidence/conflict-2.txt) |
| 복구 실습 4종 | [참여 역할과 선택 이유](docs/troubleshooting-log.md) · [실제 출력](evidence/git-actions.txt) |
| 보너스 | [squash 전후](docs/troubleshooting-log.md) · [개인 소유자 지정](.github/CODEOWNERS) |
| 평가 준비 | [22문항별 시연 순서와 답변](DEMO.md) |

## 실제 팀으로 전환할 때

- [ ] 팀원 3~5명이 참여한 저장소 URL과 권한을 확인하고, main 직접 push 차단과 PR 승인 1명 이상을 설정한다. CODEOWNERS에서 실제 리뷰어를 지정하고 리뷰 요청을 확인한다.
- [ ] 각자 맡은 작업을 GitHub 이슈로 열고 PR 본문에 해당 번호를 연결한다. 위 초안과는 별도로 실제 작성자별 Issue·PR·리뷰 URL을 여기에 기입한다.
- [ ] 한 사람당 결과물 커밋 1건 이상, 병합된 본인 PR 2건 이상, 타인 PR 리뷰 2건 이상, 본인 PR의 리뷰 반영 1회 이상을 확인한다. 각 PR의 구체적인 검토 의견과 응답을 연결한다.
- [ ] 팀이 수행한 충돌 해결 2건 이상과 복구 4종을 기록한다. 전원이 복구 기록에 적어도 한 번 참여하고 협업 가이드도 분담한다. 팀 저장소의 최종 그래프로 증빙을 갱신한다.
