# Ticket Plan Artifact

## Required content

- Link or reference to the approved Specification.
- A dependency graph listing each Ticket ID and its prerequisite IDs, in dependency order. Resolve cycles and missing prerequisites before approval.
- Proposed parallel groups by Ticket ID, or a sequential order when safety is uncertain. Document settled contracts, disjoint ownership of files and core abstractions, fixture and migration compatibility, and independent checks for each group.
- One or more vertically testable tickets.

Each Ticket includes outcome, acceptance criteria covered, scope, dependencies, ownership areas, completion criteria, parallel-safety reasoning, a risk-based test recommendation and reason, a test-time warning, and the verification approaches for all three test choices.

After all Ticket definitions and recommendations are visible, the workflow collects every plain-language test choice in one batch. It accepts tests for all Tickets, tests for no Tickets, or an explicit mixed selection. An incomplete mixed selection retains resolved choices and leaves only unresolved Tickets pending.

Every Ticket MUST record one plain-language test choice and its mapped internal implementation mode: `Add tests` maps to `tdd`; `Run existing tests only` and `Skip behavioral tests` both map to `direct`. Keep the selected test choice alongside the mode so execution and Review preserve its meaning. There is no default. The plan cannot become Approved until every Ticket has both values, and one approval covers the complete Ticket definitions, parallel groups and displayed test choices.

Status starts as `Draft` and becomes `Approved` only with explicit approval evidence. Changing a test choice or mapped mode after approval returns the plan to Draft. Pass the complete Approved plan and explicit user scope to the main agent's scheduler.
