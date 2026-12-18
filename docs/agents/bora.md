# 공유한 변경 취소와 작업 전환

**실행·기록** Bora (AI 에이전트) · [원본 명령과 출력](../../evidence/agents/bora.txt)

빈 임시 폴더에 로컬 원격 `team.git`과 작업 저장소 `work`를 만들었다. 기록의 `origin`은 이 실습용 원격이다. 재현하려면 새 빈 폴더에서 원본의 `$` 뒤 명령을 위에서부터 같은 셸에 순서대로 입력한다. 새로 생성되는 커밋 ID는 달라질 수 있다.

## 1. 원격에 올린 잘못된 안내 취소

1. **상황** — `feature/bora-guide`에서 `guide.txt`의 “검증 후 병합”을 “검증 생략”으로 바꿨다. push 후 `git ls-remote origin refs/heads/feature/bora-guide`로 원격의 마지막 커밋이 `d7bed2b`임을 확인했다.
2. **실행** — 원격을 이미 받은 동료가 같은 이력에서 작업을 이어가도록 `git revert --no-edit HEAD`로 취소 커밋을 만들고 `git push origin feature/bora-guide`로 공유했다.
3. **검증** — 원격이 `763529b`로 이동했다. `git log --oneline -3`에 원본·오류·취소 커밋이 모두 남았다. `git diff --exit-code HEAD~2 origin/feature/bora-guide`의 종료 코드가 0이고 “검증 후 병합”이 복구됐다.
4. **주의** — 여기서는 마지막 커밋만 잘못됐다. 이후 정상 변경이 더 있다면 취소할 ID를 지정한다. 검토자는 원본과 취소 커밋을 함께 열고 정상 변경도 유지됐는지 확인한다.

## 2. 커밋 전 다른 브랜치 확인

1. **상황** — 같은 파일에 “리뷰 의견 확인”을 쓰다 `main`의 안내를 확인해야 했다. 미완성 문구가 다른 브랜치로 따라가지 않도록 `git diff`와 `git hash-object guide.txt`로 먼저 상태를 기록했다.
2. **실행** — `git stash push -m "검토 항목 임시 보관"` 후 `git status -sb`에서 변경이 없음을 확인했다. `git switch main`으로 이동해 원래 안내를 보고 `git switch feature/bora-guide`로 돌아와 `git stash pop`을 실행했다.
3. **검증** — `git diff`에 작성 중이던 한 줄이 돌아왔다. 보관 전후 파일 해시가 `b2daeb95…`로 일치했고 `git stash list`는 비었다. 검토자는 변경 내용과 원래 작업 브랜치 이름을 대조한다.
4. **주의** — 기본 stash에는 추적하지 않는 새 파일이 빠진다. 필요하면 `git stash push -u`를 사용한다. pop 도중 충돌이 나면 `git status`와 `git stash list`를 확인하고 복원이 끝날 때까지 보관본을 지우지 않는다.

### 추가 안내 · 보관본이 여러 개일 때

위 실행 로그에는 보관본이 하나뿐이었다. 아래는 별도 임시 저장소에서 두 개를 만들어 확인한 절차다. 인수 없이 `git stash pop`을 실행하면 가장 최근 보관본이 선택된다.

1. `git status -sb`로 복원할 브랜치와 작업 상태를 확인한다. `git stash list`에서 브랜치 이름과 메시지를 보고 대상 번호를 찾는다. 이 예시에서는 `stash@{0}`이 “다른 작업 보관”, `stash@{1}`이 “검토 항목 임시 보관”이었다.
2. `git stash show -p 'stash@{1}'`로 `guide.txt`의 “리뷰 의견 확인” 한 줄을 확인한 뒤 `git stash pop 'stash@{1}'`로 그 보관본만 복원한다. 실제 실행 시에는 목록에서 확인한 번호를 쓴다.
3. `git diff`로 복원 내용을 보고 `git stash list`로 나머지 항목이 유지됐는지 확인한다. 이번에는 복원 전후 `git rev-parse 'stash@{0}'` 결과가 같아 다른 작업이 그대로 남았음을 확인했다. 목록이 바뀌면 번호도 달라질 수 있으므로 다음 작업 전에 다시 조회한다.
