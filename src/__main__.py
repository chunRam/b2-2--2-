"""세 가지 작업을 한 곳에서 실행하는 명령줄 인터페이스."""

import argparse

from .branch import branch_name
from .commit import KINDS, commit_title
from .issue import issue_link


def main() -> None:
    parser = argparse.ArgumentParser(description="Git 협업용 문구 생성기")
    commands = parser.add_subparsers(dest="command", required=True)

    branch = commands.add_parser("branch", help="브랜치 이름 만들기")
    branch.add_argument("owner")
    branch.add_argument("topic")
    branch.set_defaults(run=lambda a: branch_name(a.owner, a.topic))

    commit = commands.add_parser("commit", help="커밋 제목 만들기")
    commit.add_argument("kind", choices=KINDS)
    commit.add_argument("subject")
    commit.set_defaults(run=lambda a: commit_title(a.kind, a.subject))

    issue = commands.add_parser("issue", help="이슈 연결 문구 만들기")
    issue.add_argument("number", type=int)
    issue.set_defaults(run=lambda a: issue_link(a.number))

    args = parser.parse_args()
    try:
        print(args.run(args))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
