# 첫 push 전 커밋 정리

Atlas(AI 에이전트)가 [실행 로그](../../evidence/agents/atlas.txt)의 두 실습을 순서대로 수행했다. 원격이 없는 임시 저장소의 `feature/atlas-recovery`에서 긴급 수정 점검표를 작성했다. 아래 ID는 실습 당시의 값이다. 재현할 때는 빈 임시 폴더에서 로그의 `$` 뒤 명령을 같은 셸에서 순서대로 실행한다. amend와 reset을 하면 기존 커밋이 현재 브랜치의 `git log`에서 사라질 수 있다. 아래 표에 따라 실행 직전에 ID를 저장하고 로그의 고정 ID 비교 명령을 바꿔 실행한다.

| 실행 시점 | 직전에 실행할 명령 | 로그에서 해당 작업 후의 비교 명령을 대체할 명령 |
|---|---|---|
| amend 직전 | `before_amend=$(git rev-parse HEAD)` | `git diff --exit-code "$before_amend" HEAD` |
| soft reset 직전 | `before_reset=$(git rev-parse HEAD)` | 새 커밋을 만든 뒤 `git diff "$before_reset" HEAD -- checks.md` |

## 시작 전 확인

1. `git status -sb`로 브랜치와 미완성 작업을 확인한다. 이번 실습에서는 `git remote -v`가 비어 있었고 외부에 커밋을 공유하지 않았다.
2. `git diff --cached`로 다음 커밋에 들어갈 변경을 확인한다. 이미 올린 커밋은 동료가 참조할 수 있으므로 아래 두 명령으로 다시 쓰지 않는다. 공유한 변경을 취소할 때는 `git revert`로 취소 이력을 추가한다.

## 1. amend · 제목에 작업 목적 추가

1. **상황** — `18639c1`의 제목만 읽으면 어떤 단계를 추가했는지 알 수 없었다. 파일 내용은 그대로 두려 했다.
2. **실행** — `git diff --cached --exit-code`로 스테이징에 다른 변경이 없음을 확인하고 `git commit --amend -m "docs: 긴급 수정 전 오류 재현 단계 추가"`를 실행했다.
3. **결과** — `git log -1 --oneline`에서 새 ID `1ecd8c3`과 구체적인 제목을 확인했다. `git diff --exit-code 18639c1 HEAD`가 0을 반환해 두 커밋의 파일 내용이 같았다.
4. **주의** — amend는 마지막 커밋을 다시 만든다. 스테이징에 다른 변경이 있으면 기본 동작에서 그 변경도 함께 들어간다.

## 2. reset --soft · 변경을 남겨 한 단위로 다시 커밋

1. **상황** — 오류 재현 단계와 그 결과를 기록하는 단계를 한 번에 검토하려 했다. `git log -2 --oneline`으로 마지막 커밋의 부모 `ca5a396`을 확인했다.
2. **실행** — `git reset --soft HEAD~1`로 현재 브랜치를 부모로 옮겼다. `git status --short`는 첫 열에 M을 표시했다. `git diff --cached`에는 “오류를 먼저 재현한다.”가 남아 있었다.
3. **결과** — `checks.md`에 “재현 입력과 기대 결과를 기록한다.”를 덧붙였다. `git add checks.md`와 `git diff --cached --check` 후 두 줄을 함께 커밋했다. 새 ID는 `0e1592e`이고 `git diff 1ecd8c3 HEAD`에는 새로 보탠 한 줄만 표시됐다.
4. **주의** — soft reset은 스테이징과 작업 폴더를 유지한다. 기존에 스테이징한 변경이 섞이지 않도록 실행 전후에 파일 목록과 내용을 대조한다.
