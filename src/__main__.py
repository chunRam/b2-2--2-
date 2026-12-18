"""협업 문구 생성 작업을 한 곳에서 실행하는 명령줄 인터페이스."""

import argparse

from .branch import branch_name
from .hotfix import hotfix_name
from .commit import KINDS, commit_title
from .issue import issue_link
from .pr import pr_body
from .review import review_comment


def main() -> None:
    parser = argparse.ArgumentParser(description="Git 협업용 문구 생성기")
    commands = parser.add_subparsers(dest="command", required=True)

    branch = commands.add_parser("branch", help="브랜치 이름 만들기")
    branch.add_argument("owner")
    branch.add_argument("topic")
    branch.set_defaults(run=lambda a: branch_name(a.owner, a.topic))

    hotfix = commands.add_parser("hotfix", help="긴급 수정 브랜치 이름 만들기")
    hotfix.add_argument("number", type=int)
    hotfix.add_argument("topic")
    hotfix.set_defaults(run=lambda a: hotfix_name(a.number, a.topic))

    commit = commands.add_parser("commit", help="커밋 제목 만들기")
    commit.add_argument("kind", choices=KINDS)
    commit.add_argument("subject")
    commit.set_defaults(run=lambda a: commit_title(a.kind, a.subject))

    issue = commands.add_parser("issue", help="이슈 연결 문구 만들기")
    issue.add_argument("number", type=int)
    issue.set_defaults(run=lambda a: issue_link(a.number))

    pr = commands.add_parser("pr", help="PR 본문 만들기")
    pr.add_argument("number", type=int)
    pr.add_argument("--what", required=True, help="변경 사항")
    pr.add_argument("--why", required=True, help="변경 이유")
    pr.add_argument("--how", required=True, help="확인 방법과 결과")
    pr.set_defaults(run=lambda a: pr_body(a.number, a.what, a.why, a.how))

    review = commands.add_parser("review", help="코드 리뷰 의견 만들기")
    review.add_argument("path", help="저장소 기준 파일 경로")
    review.add_argument("line", type=int, help="검토할 줄 번호")
    review.add_argument("--risk", required=True, help="문제와 영향")
    review.add_argument("--suggest", required=True, help="개선 제안")
    review.set_defaults(run=lambda a: review_comment(a.path, a.line, a.risk, a.suggest))

    args = parser.parse_args()
    try:
        print(args.run(args))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
