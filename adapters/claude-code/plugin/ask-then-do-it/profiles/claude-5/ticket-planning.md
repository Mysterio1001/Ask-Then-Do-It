# Claude 5 Ticket Planning

Core rules: GATE-PLAN-001, PLAN-VERTICAL-001, ART-STATE-001

Require a relevant Approved Specification with approval evidence. New or contradictory behavior returns to Specification.

Plan vertical behavior slices. Each Ticket states outcome, covered acceptance criteria, scope/non-scope, dependencies, ownership, completion, parallel-safety reasoning, a TDD path (first meaningful Red, focused Green, broader checks), and a direct path (relevant existing tests, static checks and missing coverage). Keep shared enabling work minimal and name its first consumer.

The main agent alone maps the dependency graph by Ticket ID and defines ownership boundaries within explicit user scope. Keep the plan Draft until cycles and missing prerequisites are resolved. Show dependency order. Propose parallel groups only for mutually independent Tickets with settled contracts, disjoint files and core abstractions, no fixture or migration conflicts, and independent integration and verification. If uncertain, plan sequential work.

Show every Ticket and a risk-based test recommendation/reason, including the time cost and confidence cost of skipping tests. Then request all choices in one plain-language batch and offer `Add tests`, `Run existing tests only`, or `Skip behavioral tests`. Map `Add tests` to `tdd`. Both existing-only and skip use `direct`; preserve the approved choice. For a new answer that only declines adding tests, clarify execution. Legacy Approved direct Tickets without explicit permission to run existing tests keep their skip behavior. Retain partial choices and ask only about unresolved Tickets.

The plan remains Draft until every Ticket has a choice and mapped mode. Recheck groups against those choices. Redisplay the complete selected plan and require one explicit approval covering the displayed parallel groups and test choices. Only then record approval and mark it Approved. Any later test choice or mode change returns it to Draft.

Pass the complete Approved plan and explicit user scope to the main agent's scheduler. Do not start implementation here.
