import unittest

from src.activity import summarize


class ActivityTests(unittest.TestCase):
    def setUp(self):
        self.pr = dict(number=9, account="owner", role="Atlas", issues=["issue"],
                       base="main", mergedAt=None, decision="REVIEW_REQUIRED",
                       reviews=[dict(account="owner", role="Bora", state="COMMENTED")])

    def test_distinguish_role_from_account_and_approval(self):
        self.pr["reviews"] *= 2
        self.pr["reviews"].append(dict(account="owner", role="Atlas", state="COMMENTED"))
        result = summarize([self.pr])
        self.assertEqual(result["accounts"], ["owner"])
        self.assertEqual(result["reviewed"], {"Bora": 1})
        self.assertEqual(result["authored"], {"Atlas": 1})
        self.assertEqual((result["linked"], result["approved"], result["merged"]), (1, 0, 0))

    def test_count_only_merges_to_main(self):
        self.pr.update(mergedAt="2026-12-18T12:00:00Z", decision="APPROVED", issues=[])
        other = dict(self.pr, number=10, base="preview", decision=None)
        result = summarize([self.pr, other])
        self.assertEqual((result["linked"], result["approved"], result["merged"]), (0, 1, 1))

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            summarize([self.pr, self.pr])
