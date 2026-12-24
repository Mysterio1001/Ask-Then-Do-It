"""Check Full implementation handoffs in Core and both worker-capable adapters."""

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / "adapters/codex/plugin/ask-then-do-it/skills"
PROFILES = ROOT / "adapters/claude-code/plugin/ask-then-do-it/profiles"
STAGES = [
    path
    for mode in ("tdd", "direct")
    for path in (
        ROOT / f"core/modules/{mode}-implementation.md",
        SKILLS / f"implement-{mode}/SKILL.md",
        PROFILES / f"general/{mode}-implementation.md",
        PROFILES / f"claude-5/{mode}-implementation.md",
    )
]


def instructions(path):
    return " ".join(path.read_text(encoding="utf-8").lower().replace("`", "").split())


class TicketWorkerTests(unittest.TestCase):
    def test_worker_readiness_and_limits(self):
        for path in STAGES:
            with self.subTest(path=path):
                stage = instructions(path)
                self.assertRegex(stage, r"direct selection[^.]*requested scope")
                inputs = stage.partition("workers may use extracts")[2].split(".", 1)[0]
                for field in (
                    "one assigned approved ticket", "specification", "ticket plan", "approval evidence",
                    "completed dependencies", "instructions", "ownership", "mode", "test choice",
                ):
                    self.assertIn(field, inputs)
                self.assertRegex(stage, r"only assigned files[^.]*only authorized checks")
                self.assertRegex(stage, r"never delegate[^.]*change scope[^.]*peer work[^.]*perform review")
                self.assertRegex(stage, r"stop on missing proof[^.]*conflict[^.]*scope drift")
                self.assertNotIn("use parallel agents", stage)

    def test_broad_checks_cannot_override_another_tickets_skip_choice(self):
        for path in STAGES:
            with self.subTest(path=path):
                stage = instructions(path)
                self.assertRegex(stage, r"allowed checks[^.]*other tickets")
                self.assertRegex(stage, r"uncertain[^.]*split[^.]*report")

    def test_worker_returns_evidence_before_main_review(self):
        for path in STAGES:
            with self.subTest(path=path):
                stage = instructions(path)
                report = stage.partition("workers report to the main agent")[2].split(".", 1)[0]
                for field in (
                    "changed files", "partial edits", "raw commands", "results", "gaps", "risks", "blockers",
                ):
                    self.assertIn(field, report)
                self.assertRegex(
                    stage,
                    r"only the main agent integrates all scoped work[^.]*"
                    r"combined verification[^.]*each ticket[^.]*review[^.]*on success",
                )
                self.assertNotRegex(stage, r"\bhand [^.]* to (?:\$review-code|review)\b")
