# Claude Code General profile Ticket Planning

This General profile Full-stage module requires a proven `full` mode and an Approved Specification with approval evidence. Return to Specification when planning exposes new or contradictory product behavior.

Core rules: GATE-PLAN-001, PLAN-VERTICAL-001

Split work into vertically testable behavior, not horizontal technical layers. Each Ticket defines outcome, acceptance coverage, in/out scope, dependencies, likely ownership, completion, parallel safety, a TDD approach, and a direct approach. Keep shared enabling work minimal and name its first consumer.

The main agent alone maps the dependency graph by Ticket ID and defines ownership boundaries within explicit user scope. Keep the plan Draft until cycles and missing prerequisites are resolved. Show dependency order. Propose parallel groups only for mutually independent Tickets with settled contracts, disjoint files and core abstractions, no fixture or migration conflicts, and independent integration and verification. Uncertain parallel safety is sequential.

Use the `portable artifact envelope` defined in `orchestration.md` and emit the first complete Ticket Plan as `Draft`. Present every Ticket and its risk-based recommendation before asking in one batch for all plain-language `Add tests`, `Run existing tests only`, or `Skip behavioral tests` choices; explain that adding tests costs time and declining lowers verification confidence. Do not initially ask the user to choose `tdd`/`direct`, and never infer a missing choice. Map Add tests to `tdd`. Both existing-only and skip use `direct`; preserve the approved choice. For a new answer that only declines adding tests, clarify execution. Legacy Approved direct Tickets without explicit permission to run existing tests keep their skip behavior.

After every choice is resolved, recheck groups against those choices and display the full selected plan. Request one explicit human approval covering the displayed parallel groups and test choices. Missing choices keep the plan Draft. Only direct approval changes it to Approved. A later choice/mode change returns it to Draft and blocks affected implementation until reapproved.

Pass the complete Approved plan and explicit user scope to the main agent's scheduler. Do not start implementation here.

[CORE: PLAN-VERTICAL-001]
[CORE: GATE-PLAN-001]
[SCENARIO: FULL-PLAN]
