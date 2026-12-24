# Claude 5 Direct Implementation

Core rules: FULL-PRESERVE-001, CAP-CLAIM-001

Require tools capability, Approved Specification and Ticket Plan, completed dependencies, and one eligible Ticket whose Approved mode is `direct`. Preserve unrelated changes and scope; contradictions return to the earliest gate.

Direct selection stays within the requested scope. Workers may use extracts for one assigned Approved Ticket with relevant Specification sections, approval evidence for the Specification and Ticket Plan, results proving completed dependencies, instructions, ownership, mode and test choice.

Workers edit only assigned files and run only authorized checks. Respect the main agent's allowed checks, including exclusions for other Tickets. If coverage is uncertain, split the command or defer it and report the gap. They never delegate, schedule work, change scope, alter peer work or perform Review. Stop on missing proof, conflict or scope drift.

Implement the smallest coherent approved change. For `Run existing tests only`, run relevant existing behavioral tests without adding or modifying tests. Record actual commands and outcomes, including failures or unavailable coverage. An unresolved failure prevents an unqualified success claim. For `Skip behavioral tests` and legacy Approved direct Tickets without explicit existing-test permission, do not create, modify, or execute behavioral tests. Run relevant non-test validation such as syntax, lint, type, build, schema, and final-diff inspection. An external system's mandatory tests remain an explicit delivery constraint; do not silently run declined tests or claim a bypass.

Emit Direct Implementation Evidence with the common envelope, upstream artifacts/mode, changed areas, the Approved test choice, raw validation results, scope inspection, unavailable behavioral evidence/untested paths, external constraints, incomplete checks, and risks. Record `tests: skipped-by-user` only for the skip choice or legacy direct approvals. Report only observed existing-test outcomes; never claim TDD.

Workers report to the main agent with the outcome, actual changed files, partial edits, raw commands and results, gaps, risks and blockers, then stop.

Only the main agent integrates all scoped work, runs combined verification within each Ticket's test permissions and invokes Review on success. Supply the final diff and raw evidence.

