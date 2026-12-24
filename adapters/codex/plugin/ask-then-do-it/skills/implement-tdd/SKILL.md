---
name: implement-tdd
description: Implement an approved software ticket with red-green-refactor evidence, scope control, and proportional verification. Use when the user asks to implement a ticket or behavior backed by an approved specification and plan, or explicitly requests test-driven implementation. Do not use before the relevant requirement, specification, and ticket-plan gates have passed.
---

# Implement TDD

Implement one Approved `tdd` Ticket per assignment. Use executable tests to prevent the implementation from redefining the intended behavior.

<!-- Maintainer note: Observing the expected red state proves the test can detect the missing behavior instead of merely agreeing with existing code. -->

Match user-facing communication and generated artifacts to the user's language when discoverable.

## Resolve the top-level mode before this stage

Direct selection of this Skill chooses this Full-workflow stage, not top-level `full`. Before stage behavior, require a current-operation mode proof from `$ask-then-do-it`; never persist or reuse mode.

- Missing proof: workers stop and report to the main agent. For direct entry, stop and delegate to `$ask-then-do-it`.
- Proven `lite`: stop this Full stage and route to the Lite workflow.
- Proven `full`: continue with this stage's prerequisites and gates.

## Verify readiness

Direct selection stays within the requested scope. Workers may use extracts for one assigned Approved Ticket with relevant Specification sections, approval evidence for the Specification and Ticket Plan, results proving completed dependencies, instructions, ownership, mode and test choice.

Workers edit only assigned files and run only authorized checks. Respect the main agent's allowed checks, including exclusions for other Tickets. If coverage is uncertain, split the command or defer it and report the gap. They never delegate, schedule work, change scope, alter peer work or perform Review. Stop on missing proof, conflict or scope drift.

1. The main agent reads repository instructions, the Approved Specification, the Approved Ticket Plan and the selected Ticket. Workers verify the supplied extracts.
2. Confirm the selected Ticket has Approved mode `tdd`. Never infer TDD mode from risk, repository conventions, or another Ticket.
3. Inspect relevant code, tests, commands, and current changes.
4. Confirm dependencies are complete and the Ticket remains compatible with repository state.
5. Preserve unrelated user changes and stay inside the Ticket boundary.

If an artifact is missing, Draft, contradictory, no longer feasible, or does not prove an Approved `tdd` Ticket, stop and return to the earliest affected workflow gate.

## Establish red

- Translate the ticket's approved behavior into the smallest meaningful automated test at a public or stable boundary.
- Add or identify that test before production implementation.
- Run it and capture that it fails for the expected missing-behavior reason.
- If it passes immediately, investigate whether the behavior already exists or the test is too weak. Do not manufacture a failure or proceed without evidence.
- If it fails for setup or an unrelated defect, repair the test environment or report the blocker before implementation.

## Reach green

- Make the smallest coherent production change that satisfies the failing test.
- Do not add speculative capabilities, unrelated cleanup, or unapproved behavior.
- Run the focused test until it passes.
- Do not weaken assertions, rewrite acceptance criteria, or encode the incorrect implementation into the test.

## Refactor and verify

1. Improve names, duplication, boundaries, or structure without changing behavior.
2. Rerun the focused test after refactoring.
3. Run authorized broader unit, integration, type, lint, build, or end-to-end checks in proportion to risk.
4. Inspect the final diff for scope drift and unintended generated files.

## Handle justified exceptions

Use a test-first exception only for documentation, formatting, generated output, or a change with no reasonable automated-test surface. Before editing, state why an automated failing test is not meaningful and name the alternative verification method. Perform and report that verification.

## Use the portable artifact contract

Before creating or emitting Implementation Evidence, read the [portable artifact contract](../ask-then-do-it/references/artifact-contract.md) completely. If it is missing or unreadable, stop before artifact creation and leave the handoff pending.

## Report evidence

Emit Implementation Evidence only for work actually performed with the `tools` profile. Use the portable artifact contract for the common envelope and preserve the evidence boundary below.

Record the ticket outcome, files changed, raw commands and raw results for the observed red failure, focused green, post-refactor verification, and broader checks. Include any test-first exception rationale and alternative verification, incomplete checks, and residual risks. Do not set a completed status while a required check fails or is blocked.

Workers report to the main agent with the outcome, actual changed files, partial edits, raw commands and results, gaps, risks and blockers, then stop.

Only the main agent integrates all scoped work, runs combined verification within each Ticket's test permissions and invokes `$review-code` on success. Supply the approved artifacts, final diff, surrounding code, test changes and raw results.
