---
name: review-code
description: Independently review software changes against approved requirements, specifications, tickets, tests, and repository conventions, with actionable findings prioritized by severity. Use for current diffs, completed tickets, pull requests, explicit code-review requests, or the final review stage of the AI development workflow. A review request authorizes diagnosis and reporting, not implementation of fixes.
---

# Review Code

Review from evidence rather than the implementer's narrative. Optimize for defects the author would act on, not for commentary volume.

<!-- Maintainer note: Withholding the implementer's conclusions reduces anchoring and preserves the value of an independent pass. -->

Match user-facing communication and generated artifacts to the user's language when discoverable.

## Resolve the top-level mode before this stage

Direct selection of this Skill chooses this Full-workflow stage, not top-level `full`. Before stage behavior, require a current-operation mode proof from `$ask-then-do-it`; never persist or reuse mode.

- Missing proof: assigned reviewers stop and report to the main agent. For direct entry, stop and delegate to `$ask-then-do-it`.
- In either mode, fulfill a standalone read-only request immediately from evidence. Preserve the requested scope, depth and independence. Report findings and limits without writes. The following routes apply to formal stages.
- Proven `lite`: stop this Full stage and route to the Lite workflow.
- Proven `full`: continue with this stage's prerequisites and gates.

## Create an independent view

For Full delivery, only the main agent starts Review and only after integration and combined verification within each Ticket's test authorization. With proven `multi_agent`, automatically assign a read-only reviewer in a fresh context that did not implement the change. The reviewer must not delegate or start another Review.

Provide only the reviewer role, current Full proof, applicable instructions, Approved requirements and Specification, every in-scope Approved Ticket with its mode and test choice, the final combined diff and surrounding code, test changes and raw implementation and verification evidence. Exclude conversation history, worker conclusions, expected findings and proposed verdicts.

If delegated, wait for the reviewer to finish. The main agent must validate each finding against the evidence and integrate confirmed findings. Blocking findings prevent delivery. After authorized fixes, repeat combined verification and obtain a fresh Review under the same rules.

## Label evidence and independence

Choose and state the Review label before findings:

- Use `independent` only when a fresh reviewer context did not implement the change and was not anchored by implementer conclusions.
- If isolation is unavailable or unproven, disclose why. With tools, review the raw inputs in the main context and label it `non-independent`.
- Use `limited-evidence` when only user-supplied excerpts or incomplete raw artifacts are available. State whether the reviewer context is independent and do not claim a completed repository Review.

Never use a stronger label than the available evidence and runtime isolation can prove.

## Preserve the implementation mode

- Read and retain each Ticket's Approved `tdd` or `direct` mode.
- For a `direct` Ticket with skipped tests (including legacy approvals), retain `tests: skipped-by-user`, identify unavailable behavioral evidence, untested areas, and external test constraints. Do not execute or prescribe automatic execution of declined behavioral tests.
- A `direct` Ticket may appear complete when approved behavior is present and no blocking finding remains, without claiming TDD. For `Run existing tests only`, confirm test files were unchanged, report only observed existing-test results, and disclose unavailable coverage or unresolved failures.
- If the supplied mode conflicts with the Approved Ticket Plan, stop at the plan gate rather than choosing a route.

## Review in priority order

1. Verify every changed behavior against the approved specification and acceptance criteria.
2. Trace correctness, state transitions, failure paths, compatibility, and regressions.
3. Examine trust boundaries, authorization, validation, secrets, privacy, and destructive behavior.
4. Evaluate whether available tests would fail for likely defects and identify important untested paths while respecting the Approved Ticket’s test choice.
5. Apply all twelve Architecture and Refactoring Lenses to the changed code and its relevant impact area (`REVIEW-LENSES-001`). Read the [canonical architecture and refactoring lens contract](../ask-then-do-it/references/architecture-refactoring-lenses.md) completely immediately before the lens pass. If it is missing or unreadable, stop and do not claim a completed twelve-lens pass.

Ignore purely stylistic preferences unless they create a material maintenance, correctness, or repository-convention problem.

## Apply the twelve lenses

After reading the canonical contract, apply every lens in its fixed order. Record exactly one contract outcome per lens with evidence, while keeping this Review focused on the changed code and relevant impact area; do not imply a system-wide architecture diagnosis. Project-specific lenses may follow but must not replace, rename incompatibly, or silently skip a core lens. Preserve this stage's change-focused scope, independence labels, severity, finding validation, and systemic handoff.

For any `finding`, include its trigger, impact, evidence, and tightest location when available. Treat missing evidence as missing evidence, not as `no-finding`.

## Route systemic findings

Keep a local concern in this Review Report. Only the main agent routes a cross-module or systemic finding and affected scope to `$improve-architecture` for diagnosis. If an accepted Architecture Improvement Report already tracked the same issue, reference it instead of creating a duplicate record.

## Validate each finding

For every proposed finding:

- Confirm it is introduced or exposed by the reviewed change.
- Identify the concrete input, state, or sequence that triggers it.
- Check surrounding code for an existing guard or invariant.
- State the user or system impact.
- Point to the tightest relevant file and line location.
- Assign severity: `P0` catastrophic, `P1` urgent, `P2` normal, or `P3` minor.

Each finding must state its trigger, impact, and evidence; do not report a concern without those three anchors.

Do not report speculation as fact. State uncertainty and the missing evidence when verification is impossible.

## Use the portable artifact contract

Before creating or emitting a Review Report, read the [portable artifact contract](../ask-then-do-it/references/artifact-contract.md) completely. If it is missing or unreadable, stop before artifact creation and leave the handoff pending.

## Report findings first

List actionable findings in descending severity. Use a short title followed by one concise paragraph explaining trigger, impact, and remediation direction. Keep locations precise.

After findings, state:

- Verification performed and evidence unavailable.
- Residual risks and untested areas.
- Whether each Approved Ticket appears complete.

If no actionable findings exist, say so explicitly and still identify residual risks or verification gaps. Reviewers never modify code. A separate request for fixes goes to the main agent.

Emit a Review Report using the portable artifact contract for the common envelope. Preserve the stated Review label, evidence unavailable, residual risks, untested areas, and completion assessment in the artifact.
