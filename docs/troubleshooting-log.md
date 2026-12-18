# Git 트러블슈팅 실습 기록

[실제 전후 출력](../evidence/git-actions.txt) · [로컬 병합 이력](../evidence/graph.txt)

한 명이 역할을 나눠 실습했다. 당시 origin은 별도 디렉터리에 만든 로컬 bare 저장소였다. 기존 GitHub 원격에는 쓰지 않았다. 아래 명령은 당시의 서로 다른 실습 상황을 설명한다. 현재 브랜치에서 차례로 실행하지 않는다.

## A · L1 · 최근 커밋 메시지 보완

브랜치 이름 생성 규칙이 제목에 빠졌다. 아직 push하지 않은 상태에서 `git commit --amend -m "feat: 담당자와 주제로 feature 브랜치 이름 생성"`을 실행했다. `git log -1 --oneline`으로 `473a0a9`가 `36df6ea`로 바뀌는 것을 확인했다. 직전 커밋을 다시 만들어 ID가 달라지므로 이미 공유한 커밋에는 쓰지 않는다.

## B · L2 · 변경을 유지한 채 다시 커밋

코드와 테스트, 사용 예시의 범위를 확인하고 다시 커밋하기 위해 미공유 커밋 `f5eff6d`에서 `git reset --soft HEAD~1`을 실행했다. `git status --short`와 `git diff --cached --stat`으로 세 파일이 스테이징 영역에 남은 것을 확인했다. 변경을 잃지 않고 `7402311`로 다시 커밋했다. 부모 커밋과 기존 스테이징 상태를 먼저 확인한다. 공유 브랜치를 되감지 않는다.

## C · L3 · 작성 중인 안내 문구 보관

추적 중인 예시 파일을 수정하다 main의 병합 상태를 확인해야 했다. `git stash push -m "이슈 연결 예시 임시 보관"` 후 `git status -sb`에서 변경이 사라진 것을 확인했다. `git switch main`과 `git log -1 --oneline`으로 `2dcd69f`를 확인했다. `git switch feature/c-issue` 후 `git stash pop`으로 복원하고 `git diff`에서 이슈 예시를 확인했다. 임시 커밋 없이 작업을 전환할 수 있다. 기본 stash는 추적하지 않는 새 파일을 포함하지 않으며 복원 중 충돌이 날 수 있다.

## A · L4 · 이미 원격에 올린 변경 취소

실습용 안내 한 줄을 `389388a`로 커밋하고 로컬 원격의 `feature/a-cli`에 push했다. `git ls-remote origin refs/heads/feature/a-cli`로 원격 ID를 확인했다. 다른 작업자가 참조할 수 있는 이력을 유지하려고 `git revert --no-edit HEAD` 후 같은 브랜치에 다시 push했다. 원격이 `39b4c94`로 바뀌고 `git diff --exit-code HEAD~2 HEAD`가 0을 반환했다. 원본과 취소 커밋은 모두 남았다. 다른 변경이 겹칠 때는 충돌을 해결한 뒤 검증한다.

## 보너스 · B · L5 · 개인 브랜치 정리

첫 push 전에 `feature/b-pr`에서 `git rebase -i HEAD~2`를 실행해 두 번째 커밋을 squash했다. 코드 `c839e65`와 문서 `e76ece1`이 `1bfe263` 하나가 됐다. `git diff --exit-code`로 전후 파일 차이가 없음을 확인했다. 정리 전 ID는 최종 브랜치에서 사라져 출력 파일로 보관했다. 리베이스는 커밋 ID를 바꾸므로 동료가 기반으로 삼는 공유 이력에는 적용하지 않는다.
