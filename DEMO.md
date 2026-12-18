# B2-2 평가 시연과 답변

“한 사람이 세 역할로 실습했습니다. 이후 GitHub에서 main을 보호하고 문서 보완 PR 두 건을 열었습니다. 두 PR 모두 다른 사람의 승인을 기다리고 있습니다.”

먼저 [PR #4의 제출물 인덱스](https://github.com/chunRam/codyssey-b2-2-git-collaboration/blob/8ba7585d214cd7b91a6dcb27de8e4a74c22b06b6/SUBMISSION.md)를 열고, GitHub에서 확인한 내역과 로컬 실습을 나눠 보여준다.

## 1~8 · 자료를 열어 확인하기

| 문항 | 시연할 내용 |
|---|---|
| 1. 팀 구성 | [개인 저장소](https://github.com/chunRam/codyssey-b2-2-git-collaboration)의 참여자는 소유자 1명이다. A·B·C는 역할 이름으로, 3~5명 팀 구성 요건은 남아 있다. |
| 2. main 보호 | [GitHub 설정 캡처](https://github.com/chunRam/codyssey-b2-2-git-collaboration/blob/8ba7585d214cd7b91a6dcb27de8e4a74c22b06b6/evidence/github-main.jpg)에서 main, PR 필수, 승인 1명, 관리자 우회 금지를 짚는다. 보호 적용 이전의 로컬 병합은 별도로 설명한다. |
| 3. 이슈 연결 | [PR #3](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/3)의 `Closes #1`과 [PR #4](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/4)의 `Closes #2`를 열어 연결된 이슈와 요구사항을 확인한다. |
| 4. 작성자별 병합 | 두 PR 모두 작성자는 chunRam이며 승인 대기 중이다. 병합은 0건이다. `python3 verify.py`가 확인하는 6건은 [로컬 실습](docs/tasks.md)이다. |
| 5. 검토 반영 | 팀원의 리뷰와 반영 기록은 없다. [L3](docs/tasks.md#review3)의 자체 검토 예시로 True가 1로 처리되는 문제를 설명하고 `git show e83daa8`로 변경을 보여준다. |
| 6. 충돌 | `python3 verify.py`의 두 마커 블록을 비교한다. [첫 충돌](evidence/conflict-1.txt)에서는 두 예시를, [두 번째](evidence/conflict-2.txt)에서는 세 예시를 보존했다. |
| 7. 복구 | [전후 출력](evidence/git-actions.txt)에서 amend, reset, stash, revert를 찾는다. `git diff 389388a^ 39b4c94`가 비어 있으면 임시 변경이 취소된 것이다. |
| 8. 협업 문서 | [규칙](docs/CONTRIBUTING.md), [충돌](docs/conflict-resolution.md), [복구](docs/troubleshooting-log.md) 순으로 이동한다. |

## 9~13 · 구현 과정을 설명하기

| 문항 | 짧은 답변 |
|---|---|
| 9. 작업 단위 | 브랜치는 커밋을 가리키는 포인터다. 한 기능을 따로 테스트하고 취소할 수 있게 브랜치 이름, 제목, 이슈 연결을 분리했다. |
| 10. PR 형식 | `python3 -m src pr 12 --what 수정 --why 오류 --how 테스트통과`로 초안을 만든다. 변경 이유와 검증 결과를 구분하고 실제 이슈 번호를 확인한다. |
| 11. 리뷰 품질 | [L5](docs/tasks.md#review5)처럼 공백만 넣은 입력을 예로 들어 위험을 설명한다. 수정 후에는 같은 입력으로 실패하는지 확인한다. |
| 12. 충돌 대응 | 같은 줄에 각자 다른 명령을 썼다. 두 기능 모두 필요하므로 양쪽을 남겼다. 실제 팀에서는 두 작성자가 의도를 공유한 뒤 결과를 기록한다. |
| 13. 재현 가능한 기록 | 시작 브랜치와 변경 상태, 실행한 명령, 전후 결과와 위험을 함께 남긴다. soft reset의 경우 스테이징에 남은 파일 목록까지 확인했다. |

## 14~18 · Git 개념 설명하기

| 문항 | 짧은 답변 |
|---|---|
| 14. main 안정성 | 다음 작업의 시작점이 깨지면 모든 팀원이 같은 오류를 물려받는다. 병합 전후에 테스트를 실행하는 이유다. |
| 15. PR과 승인 | 작성자가 놓친 문제를 동료가 확인하고 변경 이유, 검토자와 수정 경위를 한곳에 남길 수 있다. |
| 16. Issue와 PR | 이슈에서 요구사항을, PR에서 구현과 검토를 찾는다. 종료 키워드로 연결하면 기본 브랜치 병합 시 해당 이슈가 닫힌다. |
| 17. reset과 revert | soft reset은 현재 브랜치의 위치를 옮기고 변경을 스테이징에 남긴다. 이미 공유했다면 취소 커밋을 추가하는 revert로 이력을 보존한다. 미완성 변경을 잠시 보관할 때는 stash를 쓴다. |
| 18. 충돌 마커 | 일반 병합에서 `<<<<<<< HEAD`는 현재 쪽, `=======`는 경계, `>>>>>>>`는 상대 쪽 끝이다. 두 번째 충돌에서 현재 쪽만 채택하면 앞의 명령 두 개가 사라진다. |

## 19~22 · 상황에 대응하기

| 문항 | 짧은 답변 |
|---|---|
| 19. 긴급 수정 | 최신 `origin/main`에서 [`hotfix/<이슈번호>-<주제>`](docs/CONTRIBUTING.md#긴급-수정용-브랜치)를 만든다. 예를 들어 `hotfix/42-reject-zero`에서 오류를 재현하고 최소 수정과 테스트를 마친다. `Fixes #42`를 적은 PR에 긴급 리뷰를 요청한다. 다른 팀원 1명 이상이 승인하면 병합하고, main 재검증 → 배포 → 정상·오류 입력 재확인 순으로 진행한다. |
| 20. 모호한 커밋 | 공유한 커밋은 ID별 변경 목적을 PR에 보완한다. 이후 커밋에는 대상과 효과를 적는다. 생성기는 알려진 모호한 표현만 걸러내므로 사람이 의미를 확인한다. |
| 21. 반복 충돌 | `git log --oneline -- docs/examples.md`로 수정이 겹친 시점을 찾는다. 기능별 자리를 미리 나누거나 문서를 분리하고 짧은 주기로 동기화한다. |
| 22. 리베이스 | [정리 전후](evidence/git-actions.txt)에서 두 커밋을 하나로 합쳤다. 파일은 같아도 ID가 바뀌므로 개인 브랜치를 처음 공유하기 전에 수행한다. |
