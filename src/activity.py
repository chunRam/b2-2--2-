"""저장한 PR 기록을 읽어 수행 역할과 GitHub 계정을 별도로 집계한다."""

import json
from collections import Counter
from pathlib import Path


def summarize(rows: list[dict]) -> dict:
    """같은 역할이 한 PR에 여러 의견을 남겨도 검토한 PR은 한 건으로 센다."""
    authors = Counter()
    reviews = Counter()
    accounts = set()
    merged = linked = approved = 0
    seen = set()
    for pr in rows:
        if pr["number"] in seen:
            raise ValueError("중복 PR 번호")
        seen.add(pr["number"])
        accounts.add(pr["account"])
        authors[pr["role"]] += 1
        linked += bool(pr["issues"])
        merged += pr["base"] == "main" and pr["mergedAt"] is not None
        approved += pr["decision"] == "APPROVED"
        reviewers = set()
        for review in pr["reviews"]:
            accounts.add(review["account"])
            if (review["role"] != pr["role"]
                    and review["state"] in {"COMMENTED", "APPROVED", "CHANGES_REQUESTED"}):
                reviewers.add(review["role"])
        reviews.update(reviewers)
    return {"accounts": sorted(accounts), "authored": dict(authors),
            "reviewed": dict(reviews), "linked": linked,
            "merged": merged, "approved": approved}


def main() -> None:
    source = Path(__file__).resolve().parents[1] / "evidence" / "github-prs.json"
    result = summarize(json.loads(source.read_text(encoding="utf-8")))
    print("저장된 기록 · GitHub 계정", ", ".join(result["accounts"]))
    for role in sorted(result["authored"].keys() | result["reviewed"].keys()):
        print(f"{role} · 담당 PR {result['authored'].get(role, 0)}건 · "
              f"다른 역할의 PR 검토 {result['reviewed'].get(role, 0)}건")
    print(f"이슈 연결 {result['linked']}건 · GitHub 승인 상태 {result['approved']}건 · "
          f"main 병합 {result['merged']}건")


if __name__ == "__main__":
    main()
