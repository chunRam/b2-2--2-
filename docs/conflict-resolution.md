# 충돌 해결 기록

## 에이전트 협업 중 발생한 충돌 2건

`f5fc580`에서 시작한 세 작업이 `docs/examples.md`의 같은 안내 한 줄을 다르게 바꿨다. 평가용 브랜치에서 Codex가 먼저 실행 위치와 게시 범위를 적은 뒤 Atlas와 Bora의 예시를 차례로 병합했다. 아래는 로컬 통합 시 실제로 발생한 비자명 충돌이다.

| 작업 · 담당 | 충돌 전 의도와 결정 | 마커 원본 | 해결 커밋 |
|---|---|---|---|
| [PR #9](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/9) 예시 · Atlas | 실행 위치를 지우면 명령을 어디서 실행할지 알 수 없다. 안내 아래에 핫픽스 예시를 따로 배치했다. | [충돌 1](../evidence/agents/conflict-1.txt) | [55cc881](https://github.com/chunRam/codyssey-b2-2-git-collaboration/commit/55cc8818725e99c7f04aabdc31d2ef561bcf27ae) |
| [PR #10](https://github.com/chunRam/codyssey-b2-2-git-collaboration/pull/10) 예시 · Bora | 기존 안내와 핫픽스를 유지하고 리뷰 예시에 위험과 제안 두 인수를 모두 남겼다. | [충돌 2](../evidence/agents/conflict-2.txt) | [8046f52](https://github.com/chunRam/codyssey-b2-2-git-collaboration/commit/8046f52bd454ba605388bb034bddb2830a349e9a) |

1. Codex가 `lab/codex-example`의 변경을 통합한 후 `git merge --no-ff lab/atlas-example`과 `git merge --no-ff lab/bora-example`을 순서대로 실행했다. 각 병합에서 `git status --short`에 `UU docs/examples.md`가 표시됐다.
2. Atlas와 Bora가 각각 예시를 독립된 줄로 두고 실행 안내도 보존하기로 합의했다. Codex가 매번 마커를 제거한 뒤 `git add docs/examples.md`, `git diff --cached --check`, `git commit`으로 해결했다.
3. 두 에이전트가 `8046f52`의 [예시 파일](https://github.com/chunRam/codyssey-b2-2-git-collaboration/blob/8046f52bd454ba605388bb034bddb2830a349e9a/docs/examples.md)을 다시 확인했다. 핫픽스 출력은 `hotfix/42-reject-zero`였고 리뷰 명령은 경로·줄 번호와 위험·제안을 모두 출력했다.
4. 전체 이력이 있으면 `git show --cc 55cc881`과 `git show --cc 8046f52`로 양쪽 부모와 결과를 비교한다. 다음 작업부터 안내 문장은 통합 담당이 유지하고 기능 담당자는 자기 예시 줄만 수정한다.

## 초기 1인 실습

한 명이 A, B, C의 작업을 같은 커밋 `4affe64`에서 시작했다. 세 역할이 모두 [예시 파일](examples.md)의 같은 안내 문장을 자기 예시로 교체했다. 두 차례 모두 같은 파일의 같은 구간을 다르게 바꾼 비자명 충돌이다.

| 충돌과 원본 | 같은 구간에서 겹친 변경 | 해결 커밋 | 결과 |
|---|---|---|---|
| [1 · L2](../evidence/conflict-1.txt) | B의 커밋 ↔ A의 브랜치 | [7c73430](https://github.com/chunRam/codyssey-b2-2-git-collaboration/commit/7c73430143c6e0688d69fe848a6be37fca533eb4) | 예시 2개 보존 · 테스트 6개 통과 |
| [2 · L3](../evidence/conflict-2.txt) | C의 이슈 ↔ A·B의 두 명령 | [2661333](https://github.com/chunRam/codyssey-b2-2-git-collaboration/commit/2661333fa1d766b7cd6973c8493669f8d8cda62f) | 예시 3개 보존 · 테스트 9개 통과 |

## 비자명 충돌을 판단하고 해결하는 기준

1. `git status --short`로 경로를 찾고 공통 조상과 양쪽 변경을 비교한다. 같은 파일의 같은 구간을 다르게 수정했거나, 한쪽의 이동·삭제와 다른 쪽의 내용 수정이 충돌하면 비자명 충돌로 본다. 파일명이 같다는 사실만으로 판단하지 않는다.
2. 일반 병합에서 `<<<<<<< HEAD` 아래는 현재 작업 브랜치, `=======`는 경계, `>>>>>>>`는 들어오는 변경의 끝이다. 이동·삭제 충돌은 마커 없이도 발생할 수 있다.
3. 한쪽만 남겼을 때 사라지는 기능을 찾는다. 두 사례 모두 각 명령이 독립적으로 필요해 실행 순서대로 합쳤다. 마커 제거 후 명령 개수와 테스트 결과를 확인한다.

**반복 방지** — 이슈에 파일과 담당 구간을 적는다. 예를 들어 A는 `src/branch.py`, B는 `src/commit.py`, C는 `src/issue.py`와 각 기능의 예시를 맡는다. `docs/examples.md`의 공통 안내 문장은 통합 담당 한 명만 편집한다. 같은 구간을 다시 수정해야 하면 먼저 병합된 내용을 반영하거나 예시를 기능별 파일로 분리한다.

## 1. B의 커밋 제목과 A의 브랜치 이름

- [L2 작업](tasks.md#pr2) · 작성 B, 상대 A · [실제 충돌 마커](../evidence/conflict-1.txt)
- A의 작업이 먼저 통합된 뒤 `feature/b-commit`에서 `git merge main`을 실행했다. `git status --short`에 `UU docs/examples.md`가 표시됐다.
- 현재 쪽은 커밋 명령, main 쪽은 브랜치 명령이었다. 각각 다른 기능이므로 양쪽 내용을 남기고 실제 작업 순서에 맞춰 브랜치 다음에 커밋을 배치했다.
- 해결 커밋 `7c73430`에서 예시 2개를 확인했다. 테스트 6개를 통과한 뒤 `2dcd69f`로 통합했다. 다음에는 기능별 예시 자리를 미리 나눈다.

## 2. C의 이슈 문구와 A·B가 합친 두 예시

- [L3 작업](tasks.md#pr3) · 작성 C, 상대 A·B · [실제 충돌 마커](../evidence/conflict-2.txt)
- `feature/c-issue`에서 `git merge main`을 실행하니 같은 경로에 다시 `UU`가 표시됐다. 현재 쪽만 선택하면 이미 합친 두 명령이 사라진다.
- main의 두 예시 뒤에 이슈 연결 문구를 추가했다. 해결 커밋 `2661333`에 세 명령이 모두 있다. 테스트 9개 통과 후 `3361362`로 통합했다. 공유 문서는 먼저 병합된 작업을 수시로 반영한다.

## 작업 절차와 재현

당시 두 작업 모두 아래 순서를 사용했다. 마지막에는 실습 저장소의 main에서 각 작업을 `git merge --no-ff`로 병합했다.

```text
git merge main
git status --short
양쪽 변경을 확인하고 docs/examples.md에서 마커를 제거한 뒤 내용을 통합
git add docs/examples.md
git diff --cached --check
git commit -m "merge: 보존한 예시와 해결 내용 설명"
python3 -m unittest discover
```

현재 폴더에서 **`python3 verify.py`** 를 실행하면 두 해결 커밋의 부모와 공통 조상을 읽어 임시 파일에서 충돌을 다시 일으킨다. 원래 작업 파일은 바꾸지 않는다. `git show --cc 7c73430`과 `git show --cc 2661333`으로 해결 결과도 확인할 수 있다.
