"""Exercise the Full workflow's first-match dispatch rules, not a live host."""

import itertools
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CORE = ROOT / "core/modules"
SKILLS = ROOT / "adapters/codex/plugin/ask-then-do-it/skills"
PROFILES = ROOT / "adapters/claude-code/plugin/ask-then-do-it/profiles"
ROUTERS = (
    CORE / "orchestration.md",
    SKILLS / "ask-then-do-it/references/full-routing.md",
    PROFILES / "general/orchestration.md",
    PROFILES / "claude-5/orchestration.md",
)


def dispatch_rows(path):
    text = path.read_text(encoding="utf-8")
    header = "| Ready | Active | Free | Action |"
    if text.count(header) != 1:
        raise AssertionError(f"{path.name} needs a single Full dispatch table")
    lines = text.split(header, 1)[1].strip().splitlines()
    rows = []
    for line in lines[1:]:
        if not line.startswith("|"):
            break
        ready, active, free, action = (cell.strip() for cell in line.strip("|").split("|"))
        rows.append(((ready, active, free), action))
    return rows


def matches(rule, count):
    if rule == "*":
        return True
    if rule.endswith("+"):
        return count >= int(rule[:-1])
    return count == int(rule)


class TicketDispatchTests(unittest.TestCase):
    def check_dispatch(self, path):
        rows = dispatch_rows(path)
        used = set()
        for ready, active, free in itertools.product(range(5), range(4), range(4)):
            if active + free > 3:
                continue
            state = (ready, active, free)
            with self.subTest(router=path, ready=ready, active=active, free=free):
                # With active work, take a safe replacement immediately if possible.
                if active:
                    expected = "dispatch" if ready and free else "wait"
                elif not ready:
                    expected = "reconcile"
                elif min(ready, free) >= 2:
                    expected = "dispatch"
                else:
                    expected = "local"
                for i, (match, action) in enumerate(rows):
                    if all(matches(rule, value) for rule, value in zip(match, state)):
                        used.add(i)
                        self.assertEqual(action, expected)
                        break
                else:
                    self.fail(f"No action for {state}")
        self.assertEqual(used, set(range(len(rows))), "unreachable dispatch rule")

    def test_core_dispatch(self):
        self.check_dispatch(ROUTERS[0])

    def test_isolated_packages_dispatch_like_core(self):
        for path in ROUTERS[1:]:
            with self.subTest(router=path):
                self.check_dispatch(path)

    def test_full_dispatch_boundaries(self):
        for path in ROUTERS:
            with self.subTest(router=path):
                text = " ".join(path.read_text(encoding="utf-8").lower().split())
                self.assertRegex(text, r"main agent alone[^.]*schedul")
                self.assertRegex(text, r"approved (parallel )?group|plan approval for that group")
                self.assertRegex(text, r"three minus active|3 - active")
                self.assertRegex(text, r"automatically [^.]*worker per [^.]*ticket")
                self.assertIn("partial edits", text)
                self.assertRegex(text, r"dependents blocked|block dependents")
                self.assertRegex(text, r"combined verification[^.]*test (authorization|permission)")
                self.assertIn("exclude declined tests", text)

    def test_generic_offers_handoff_only(self):
        body = (ROOT / "adapters/generic-prompts/orchestration.md").read_text(encoding="utf-8")
        self.assertNotIn("| Ready | Active | Free | Action |", body)
        self.assertIn("approved parallel groups", body.lower())
        self.assertIn("do not dispatch", body.lower())

    def test_scope_and_permission_guards_precede_every_dispatch(self):
        # A worker can collide with an active peer while another Ticket is ready.
        for path in ROUTERS:
            with self.subTest(router=path):
                before_table = path.read_text(encoding="utf-8").split("| Ready |", 1)[0].lower()
                self.assertIn("block dependents", before_table)
                self.assertRegex(before_table, r"scope drift[^.]*pause affected work")
                self.assertIn("partial edits", before_table)
                self.assertRegex(before_table, r"allowed checks[^.]*all approved test choices")
                self.assertIn("local and delegated", before_table)
