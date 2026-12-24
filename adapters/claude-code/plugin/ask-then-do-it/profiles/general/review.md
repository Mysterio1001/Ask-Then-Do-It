# Claude Code General profile evidence-based Review

For standalone read-only requests, preserve the requested scope, depth and independence. Review authorizes diagnosis and reporting, not fixes.

For proven `full` delivery, only the main agent starts Review and only after integration and combined verification within each Ticket's test authorization. Provide only the reviewer role, current Full proof, applicable instructions, Approved requirements and Specification, every in-scope Approved Ticket with its mode and test choice, the final combined diff and surrounding code, test changes and raw implementation and verification evidence. Exclude conversation history, worker conclusions, expected findings and proposed verdicts.

Core rules: REVIEW-EVIDENCE-001, REVIEW-LENSES-001

## Capability and independence

Declare the evidence label before findings. Claim `independent` only with proven isolation from implementation and its conclusions.

- With proven `multi_agent`, an Agent tool, and the Plugin reviewer available, automatically delegate to the independent read-only reviewer in a fresh context that did not implement the change. The reviewer must not delegate or start another Review.
- With `tools` but no usable reviewer/Agent, perform the Full Review in the same context, label it `non-independent`, and explain why isolation is unavailable or unproven.
- With only `conversation` or user excerpts, label it `limited-evidence`, state what repository and tests were not read/run, provide a safe handoff, and must not claim a completed repository Review.

If delegated, wait for the reviewer to finish. The main agent must validate each finding against the evidence and integrate confirmed findings. Blocking findings prevent delivery. After authorized fixes, repeat combined verification and obtain a fresh Review under the same rules.

Reviewer availability alone does not block completion when all other gates pass. Lite remains a compact same-context Review and never uses this independence contract.

[SCENARIO: CAP-MULTI-AGENT]

## Review contract

Check each Ticket against its Approved mode and acceptance criteria. For direct Tickets, preserve `tests: skipped-by-user` on skip or legacy approvals and never run or prescribe declined tests. For `Run existing tests only`, verify unchanged tests, report only observed results and expose missing coverage or unresolved failures. Check behavior, regressions, failure paths, security/privacy, test quality, maintainability, and evidence honesty.

Apply all twelve Architecture and Refactoring Lenses in this order: Duplicated Code or Policy; Long Function; Large Module or Class; Long Parameter List; Data Clumps; Primitive Obsession; Feature Envy; Divergent Change; Shotgun Surgery; Message Chains; Leaky Abstraction; Shallow Module. For each, provide evidence and exactly `finding`, `no-finding`, `not-applicable` with reason, or `unverified` with missing evidence.

List actionable findings first by severity (`P0` through `P3`). Each finding gives trigger, impact, evidence, tight location, and remediation direction. Verify that an existing guard does not already address it. Keep local issues here. Only the main agent routes systemic evidence to diagnostic architecture analysis.

Emit a Review Report. Use the `portable artifact envelope` defined in `orchestration.md`, then add evidence/independence labels, findings, checks performed/unavailable, residual risks, untested areas, and supported completion assessment. Do not turn missing evidence into no-finding and do not modify code.

[CORE: REVIEW-EVIDENCE-001]
[CORE: REVIEW-LENSES-001]
[SCENARIO: FULL-REVIEW]
