# Claude 5 TDD Implementation

Core rules: TDD-RED-001, CAP-CLAIM-001

Require tools capability, approved upstream artifacts, completed dependencies, and one eligible Ticket whose Approved mode is `tdd`. Preserve unrelated changes and ticket scope; contradictions return to the earliest gate.

Direct selection stays within the requested scope. Workers may use extracts for one assigned Approved Ticket with relevant Specification sections, approval evidence for the Specification and Ticket Plan, results proving completed dependencies, instructions, ownership, mode and test choice.

Workers edit only assigned files and run only authorized checks. Respect the main agent's allowed checks, including exclusions for other Tickets. If coverage is uncertain, split the command or defer it and report the gap. They never delegate, schedule work, change scope, alter peer work or perform Review. Stop on missing proof, conflict or scope drift.

Add or identify the smallest meaningful test. Observe the expected Red before production changes; a passing test requires investigation, and unrelated/setup failure is not valid Red. Make the smallest coherent change to Reach Green. Refactor without behavior change, rerun focused tests, then run proportional broader checks and inspect the final diff. Never weaken a test or acceptance criterion.

Declare before editing when automated Red is not meaningful and name the alternative check. Record the common evidence envelope, upstream inputs, mode, changed files, raw Red/Green/refactor/broader results, exceptions, incomplete checks, and risks in Implementation Evidence. Do not mark complete while required checks fail.

Workers report to the main agent with the outcome, actual changed files, partial edits, raw commands and results, gaps, risks and blockers, then stop.

Only the main agent integrates all scoped work, runs combined verification within each Ticket's test permissions and invokes Review on success. Supply the final diff and raw evidence.

