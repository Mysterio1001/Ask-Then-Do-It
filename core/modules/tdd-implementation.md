# Test-Driven Implementation

## Purpose

Implement one approved `tdd` Ticket per assignment while preserving executable evidence that tests can detect the intended behavior.

## Capability requirement

Formal completion requires `tools`. A `conversation` host MAY provide an explicitly unexecuted proposal but MUST NOT emit completed Implementation Evidence.

## Contract

- Require approved upstream artifacts, completed dependencies and an eligible Ticket whose Approved implementation mode is `tdd`.
- Direct selection stays within the requested scope. Workers may use extracts for one assigned Approved Ticket with relevant Specification sections, approval evidence for the Specification and Ticket Plan, results proving completed dependencies, instructions, ownership, mode and test choice.
- Workers edit only assigned files and run only authorized checks. Respect the main agent's allowed checks, including exclusions for other Tickets. If coverage is uncertain, split the command or defer it and report the gap. They never delegate, schedule work, change scope, alter peer work or perform Review. Stop on missing proof, conflict or scope drift.
- Preserve unrelated user changes and stay inside the ticket boundary.
- Add or identify the smallest meaningful test for approved behavior.
- Execute it and observe failure for the expected missing-behavior reason (`TDD-RED-001`).
- If it passes immediately, investigate existing behavior or test weakness rather than manufacturing failure.
- Make the smallest coherent production change that passes.
- Execute focused verification, refactor without behavior change, and execute authorized broader checks proportional to risk.
- Never weaken acceptance criteria or tests to fit an incorrect implementation.
- Declare a test-first exception and alternative verification before editing when automated failure is not meaningful.
- Return to the earliest affected gate when implementation evidence contradicts an approved artifact.
- Record raw commands, results, changed areas, exceptions, and residual risks in Implementation Evidence.
- Workers report to the main agent with the outcome, actual changed files, partial edits, raw commands and results, gaps, risks and blockers, then stop.
- Only the main agent integrates all scoped work, runs combined verification within each Ticket's test permissions and invokes Review on success. Supply approved artifacts, final diff and raw results.
