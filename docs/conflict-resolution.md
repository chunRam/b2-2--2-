# 충돌 해결 기록

한 명이 A, B, C의 작업을 같은 커밋 `4affe64`에서 시작했다. 세 역할이 모두 [예시 파일](examples.md)의 같은 안내 문장을 자기 예시로 교체했다. 두 차례 모두 같은 파일의 같은 구간을 다르게 바꾼 비자명 충돌이다.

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
