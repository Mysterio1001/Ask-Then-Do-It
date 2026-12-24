"""Check the published Full Review instructions, without simulating a host."""

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PROFILES = ROOT / "adapters/claude-code/plugin/ask-then-do-it/profiles"
REVIEWS = (
    ROOT / "core/modules/review.md",
    ROOT / "adapters/codex/plugin/ask-then-do-it/skills/review-code/SKILL.md",
    PROFILES / "general/review.md",
    PROFILES / "claude-5/review.md",
)


class TicketReviewerTests(unittest.TestCase):
    def check_rules(self, *rules):
        for path in REVIEWS:
            text = " ".join(path.read_text(encoding="utf-8").lower().split())
            for rule in rules:
                with self.subTest(module=path.relative_to(ROOT), rule=rule):
                    self.assertTrue(rule in text, f"Missing Review rule: {rule}")

    def test_fresh_reviewer_gets_scoped_evidence_only(self):
        self.check_rules(
            "only after integration and combined verification",
            "fresh context that did not implement the change",
            "provide only", "every in-scope approved ticket with its mode and test choice",
            "final combined diff", "test changes", "raw implementation and verification",
            "exclude conversation history, worker conclusions, expected findings and proposed verdicts",
            "read-only", "must not delegate or start another review",
        )

    def test_main_agent_closes_the_review(self):
        self.check_rules(
            "wait for the reviewer", "validate each finding", "integrate confirmed findings",
            "blocking findings prevent delivery",
            "after authorized fixes, repeat combined verification and obtain a fresh review",
        )

    def test_assigned_codex_reviewer_never_starts_another_operation(self):
        body = REVIEWS[1].read_text(encoding="utf-8").lower()
        self.assertRegex(body, r"missing proof[^.]*assigned reviewers stop and report")
        self.assertRegex(body, r"provide only[^.]*current full proof")

    def test_scope_and_fallback(self):
        self.check_rules(
            "standalone", "lite", "`independent`", "`non-independent`", "`limited-evidence`",
            "tests: skipped-by-user", "run existing tests only",
        )
