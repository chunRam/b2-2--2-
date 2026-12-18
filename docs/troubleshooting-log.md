# Git 트러블슈팅 실습 기록

## 에이전트별 실행 기록

| 수행 역할 | 상황과 검증 | 실행 순서와 원본 |
|---|---|---|
| Atlas · amend | 제목을 구체화한 뒤 `18639c1`과 `1ecd8c3`의 파일 차이가 없었다. | [안내](https://github.com/chunRam/codyssey-b2-2-git-collaboration/blob/preview/b2-2-agents/docs/agents/atlas.md) · [출력](https://github.com/chunRam/codyssey-b2-2-git-collaboration/blob/preview/b2-2-agents/evidence/agents/atlas.txt) |
| Atlas · reset | `--soft` 후 스테이징에 남은 문장을 새 문장과 함께 `0e1592e`로 기록했다. | [절차](https://github.com/chunRam/codyssey-b2-2-git-collaboration/blob/preview/b2-2-agents/docs/agents/atlas.md) · [출력](https://github.com/chunRam/codyssey-b2-2-git-collaboration/blob/preview/b2-2-agents/evidence/agents/atlas.txt) |
| Bora · revert | 별도 로컬 원격에 push한 `d7bed2b`를 `763529b`로 취소했다. 원격 복구본과 원래 파일의 diff는 비었다. | [절차](https://github.com/chunRam/codyssey-b2-2-git-collaboration/blob/preview/b2-2-agents/docs/agents/bora.md) · [출력](https://github.com/chunRam/codyssey-b2-2-git-collaboration/blob/preview/b2-2-agents/evidence/agents/bora.txt) |
| Bora · stash | 전환 전후 파일 해시 `b2daeb95…`가 같았다. 여러 보관본에서 하나만 복원하는 방법도 확인했다. | [절차](https://github.com/chunRam/codyssey-b2-2-git-collaboration/blob/preview/b2-2-agents/docs/agents/bora.md) · [출력](https://github.com/chunRam/codyssey-b2-2-git-collaboration/blob/preview/b2-2-agents/evidence/agents/bora.txt) |
| Codex · stash | 미커밋 오류를 보관하고 main을 확인한 뒤 복원했다. 아래의 검사에서 동일한 오류가 다시 검출됐다. | [검사 로그](https://github.com/chunRam/codyssey-b2-2-git-collaboration/blob/preview/b2-2-agents/evidence/agents/codex.txt) |

### Codex의 검토 반영 실습

1. 격리한 복제본에서 추적 파일에 줄 끝 공백을 넣었다. `git diff --check origin/main...HEAD`는 0이었고 `git diff --check`는 2였다.
2. `git add` 후에는 `git diff --cached --check`에서만 오류가 검출됐다. `git restore --staged`로 스테이징을 해제했다.
3. `git stash push`로 보관하고 main에서 작업 폴더가 깨끗한지 확인했다. 원래 브랜치에서 `git stash pop` 후 같은 줄의 오류가 다시 검출됐다.
4. 공백을 제거하고 스테이징 전후와 커밋 후 검사를 모두 통과했다. 검사 시점에 맞는 명령을 사용해야 한다. 로그의 줄 끝 공백은 문서 저장 시 정리했다.

## 초기 1인 실습

[실제 전후 출력](../evidence/git-actions.txt) · [로컬 병합 이력](../evidence/graph.txt)

한 명이 역할을 나눠 진행했다. 당시 `origin`은 로컬에 만든 별도 bare 저장소였다. 각 절은 서로 다른 시점의 기록이다. 현재 저장소에서 이어서 실행하지 않는다.

## 공유 여부에 따른 선택

| 시작 상태 | 선택 | 작업 뒤 확인할 것 |
|---|---|---|
| 아직 push하지 않은 마지막 커밋의 제목만 바꾼다 | [amend](#amend) | 새 ID와 제목, 파일 변경 여부 |
| 미공유 커밋을 풀고 변경을 다시 묶는다 | [reset --soft](#reset) | 브랜치가 부모로 이동하고 변경은 스테이징에 유지됨 |
| 원격에 올려 동료가 가져갔을 수 있다 | [revert](#revert) | 원본과 취소 커밋이 모두 남음 |
| 커밋 전 다른 브랜치로 잠시 이동한다 | [stash](#stash) | 복원 뒤 원래 diff와 일치 |

공유한 브랜치를 reset한 뒤 강제로 덮어쓰면 동료가 가진 이력과 어긋난다. revert는 취소 커밋을 추가하므로 동료도 기존 이력에서 이어서 변경을 받을 수 있다.

<a id="amend"></a>
## amend · A · L1 · 최근 커밋 메시지 보완

1. **상황** — 첫 push 전 제목에 브랜치 생성 규칙이 빠졌다. 메시지만 고치려면 스테이징에 다른 변경이 없는지 확인한다.
2. **실행** — `git commit --amend -m "feat: 담당자와 주제로 feature 브랜치 이름 생성"`을 실행했다.
3. **결과** — `git log -1 --oneline`에서 [473a0a9 → 36df6ea](https://github.com/chunRam/codyssey-b2-2-git-collaboration/blob/f5fc580162562b2c1f463730d7f01c5c46da5007/evidence/git-actions.txt#L1-L3)로 바뀌었다.
4. **주의** — 직전 커밋을 새로 만들므로 공유한 커밋에는 쓰지 않는다.

<a id="reset"></a>
## reset · B · L2 · 변경을 유지한 채 다시 커밋

1. **상황** — 미공유 커밋 `f5eff6d`의 코드, 테스트와 예시를 다시 검토하려고 했다.
2. **실행** — `git reset --soft HEAD~1` 후 `git status --short`와 `git diff --cached --stat`을 실행했다.
3. **결과** — [세 파일이 스테이징에 남은 출력](https://github.com/chunRam/codyssey-b2-2-git-collaboration/blob/f5fc580162562b2c1f463730d7f01c5c46da5007/evidence/git-actions.txt#L5-L14)을 확인하고 `git commit -m "feat: 커밋 유형과 한 줄 제목 검사 및 예시 추가"`로 `7402311`을 만들었다.
4. **주의** — 부모 커밋이 있는지, 이미 스테이징한 변경이 섞이지 않는지 먼저 확인한다.

<a id="revert"></a>
## revert · A · L4 · 이미 원격에 올린 변경 취소

1. **상황** — 임시 안내 문구를 `389388a`로 커밋하고 로컬 원격의 `feature/a-cli`에 push했다. 공유 이력을 보존하려고 했다.
2. **실행** — `git ls-remote origin refs/heads/feature/a-cli`로 원격 ID를 확인하고 `git revert --no-edit HEAD` 후 같은 브랜치에 다시 push했다.
3. **결과** — [원격 ID와 비교 결과](https://github.com/chunRam/codyssey-b2-2-git-collaboration/blob/f5fc580162562b2c1f463730d7f01c5c46da5007/evidence/git-actions.txt#L40-L47)에서 취소 커밋 `39b4c94`와 `git diff --exit-code HEAD~2 HEAD`의 종료 코드 0을 확인했다. 지금은 `git diff --exit-code 389388a^ 39b4c94`로 비교한다.
4. **주의** — 당시 대상은 마지막 커밋이었다. 이후 변경이 있으면 취소할 ID를 지정하고, 겹친 변경은 충돌 해결 뒤 다시 검증한다.

<a id="stash"></a>
## stash · C · L3 · 작성 중인 안내 문구 보관

1. **상황** — 추적 중인 예시 파일을 수정하다 임시 커밋 없이 main의 통합 상태를 확인해야 했다.
2. **실행** — `git stash push -m "이슈 연결 예시 임시 보관"` 후 `git status -sb`로 깨끗한 상태를 확인했다. `git switch main`과 `git log -1 --oneline`으로 `2dcd69f`를 확인했다.
3. **결과** — `git switch feature/c-issue` 후 `git stash pop`으로 복원했다. [git diff 출력](https://github.com/chunRam/codyssey-b2-2-git-collaboration/blob/f5fc580162562b2c1f463730d7f01c5c46da5007/evidence/git-actions.txt#L16-L38)에 이슈 예시가 다시 보였다.
4. **주의** — 기본 stash는 추적하지 않는 새 파일을 포함하지 않는다. 복원 중 충돌이 나면 파일 상태와 `git stash list`를 확인한다.

## 보너스 · B · L5 · 개인 브랜치 정리

1. **조건** — 첫 push 전 개인 브랜치에서만 정리한다. `git status`와 `git log -2 --oneline`으로 작업 상태와 대상 두 건을 확인하고 정리 전 ID를 적는다.
2. **실행** — `feature/b-pr`에서 `git rebase -i HEAD~2`를 실행해 첫 커밋은 pick, 두 번째는 squash로 합쳤다.
3. **결과** — [정리 전후 출력](https://github.com/chunRam/codyssey-b2-2-git-collaboration/blob/f5fc580162562b2c1f463730d7f01c5c46da5007/evidence/git-actions.txt#L49-L57)에서 코드 `c839e65`와 문서 `e76ece1`이 `1bfe263` 하나가 됐다. 당시 `git diff --exit-code`로 파일 차이가 없음을 확인했다.
4. **주의** — 정리 전 ID는 최종 브랜치에 남지 않는다. 동료가 기반으로 사용하는 공유 이력에는 적용하지 않는다. 진행 중 의도와 다르면 `git rebase --abort`로 중단한다.
