"""Check the planning instructions shipped to each Full workflow host."""

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PROFILES = ROOT / "adapters/claude-code/plugin/ask-then-do-it/profiles"
PLANNERS = (
    ROOT / "core/modules/ticket-planning.md",
    ROOT / "adapters/codex/plugin/ask-then-do-it/skills/plan-tickets/SKILL.md",
    PROFILES / "general/ticket-planning.md",
    PROFILES / "claude-5/ticket-planning.md",
)
GENERIC = ROOT / "adapters/generic-prompts/ticket-planning.md"
ARTIFACT = ROOT / "core/artifacts/ticket-plan.md"


def instructions(path):
    return " ".join(path.read_text(encoding="utf-8").lower().replace("`", "").split())


class ParallelPlanningTests(unittest.TestCase):
    def test_main_agent_validates_the_graph_before_approval(self):
        for path in (*PLANNERS, GENERIC):
            with self.subTest(path=path):
                plan = instructions(path)
                self.assertRegex(plan, r"main agent alone [^.]*dependency graph[^.]*ownership")
                self.assertRegex(plan, r"draft[^.]*cycles[^.]*missing prerequisites")
                self.assertIn("user scope", plan)

    def test_parallel_group_requires_all_safety_conditions(self):
        for path in (*PLANNERS, GENERIC):
            with self.subTest(path=path):
                plan = instructions(path)
                rule = plan.partition("parallel groups only")[2].split(".", 1)[0]
                for condition in (
                    "independent tickets", "settled contracts", "disjoint files and core abstractions",
                    "no fixture or migration conflicts", "independent integration and verification",
                ):
                    self.assertIn(condition, rule)
                self.assertRegex(plan, r"uncertain[^.]*sequential")

    def test_approved_groups_travel_with_the_plan(self):
        for path in (*PLANNERS, ARTIFACT):
            with self.subTest(path=path):
                plan = instructions(path)
                self.assertRegex(plan, r"approval [^.]*parallel groups")
                self.assertRegex(plan, r"complete approved plan[^.]*scheduler")
                self.assertNotIn("first eligible ticket", plan)

    def test_conversation_only_hands_off_grouping(self):
        plan = instructions(GENERIC)
        self.assertRegex(plan, r"approved parallel groups[^.]*tools-capable handoff")
        self.assertIn("never delegate or execute", plan)
        self.assertNotIn("first eligible ticket", plan)
