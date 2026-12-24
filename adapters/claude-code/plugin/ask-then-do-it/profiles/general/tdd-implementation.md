# Claude Code General profile TDD implementation

This General profile Full-stage module requires proven `tools`, proven `full` mode, an Approved Specification, an Approved Ticket Plan, completed dependencies and one eligible Ticket whose Approved mode is `tdd`. Never infer that mode. Stop at the earliest missing, contradicted, or obsolete gate and preserve unrelated work.

Core rules: TDD-RED-001

Direct selection stays within the requested scope. Workers may use extracts for one assigned Approved Ticket with relevant Specification sections, approval evidence for the Specification and Ticket Plan, results proving completed dependencies, instructions, ownership, mode and test choice.

Workers edit only assigned files and run only authorized checks. Respect the main agent's allowed checks, including exclusions for other Tickets. If coverage is uncertain, split the command or defer it and report the gap. They never delegate, schedule work, change scope, alter peer work or perform Review. Stop on missing proof, conflict or scope drift.

Before production, add or identify the smallest meaningful stable-boundary test and observe the expected failing test for the missing behavior. A setup or unrelated failure is not Red. If the test passes immediately, investigate existing behavior or test weakness. Declare a test-first exception and alternative check before editing only when no meaningful automated surface exists.

Make the smallest coherent production change for Green; do not weaken assertions or encode an incorrect result. Rerun the focused test, then Refactor names, duplication, boundaries, or structure without behavior change and rerun it. Perform risk-proportional broader verification and inspect final diff/status for scope drift.

Produce Implementation Evidence only for work actually observed with tools. Use the `portable artifact envelope` defined in `orchestration.md`, then add the Approved inputs and mode, changed files, raw Red/Green/post-Refactor/broader commands and results, exceptions, unavailable checks and risks. Do not mark completion while a required check fails.

Workers report to the main agent with the outcome, actual changed files, partial edits, raw commands and results, gaps, risks and blockers, then stop.

Only the main agent integrates all scoped work, runs combined verification within each Ticket's test permissions and invokes Review on success. Supply the final diff and raw evidence.

[CORE: TDD-RED-001]
[SCENARIO: FULL-TDD]
