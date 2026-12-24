# Evidence-Based Review

## Purpose

Evaluate delivered changes against approved intent and raw evidence, prioritizing defects the author should act on.

## Full delivery handoff

For standalone read-only requests, preserve the requested scope, depth and independence. Lite keeps its compact same-context Review.

For Full delivery, only the main agent starts Review and only after integration and combined verification within each Ticket's test authorization. With proven `multi_agent`, automatically assign a read-only reviewer in a fresh context that did not implement the change. The reviewer must not delegate or start another Review.

Provide only the reviewer role, current Full proof, applicable instructions, Approved requirements and Specification, every in-scope Approved Ticket with its mode and test choice, the final combined diff and surrounding code, test changes and raw implementation and verification evidence. Exclude conversation history, worker conclusions, expected findings and proposed verdicts.

If delegated, wait for the reviewer to finish. The main agent must validate each finding against the evidence and integrate confirmed findings. Blocking findings prevent delivery. After authorized fixes, repeat combined verification and obtain a fresh Review under the same rules.

## Contract

- Review the approved Specification, Ticket, selected implementation mode, diff, surrounding code, available test changes, and raw verification results (`REVIEW-EVIDENCE-001`).
- Preserve the Approved implementation mode throughout the Review.
- For a `direct` Ticket with the skip choice (including legacy approvals), retain `tests: skipped-by-user`, state unavailable behavioral evidence and untested areas, and MUST NOT execute or prescribe automatic execution of declined behavioral tests.
- For `Run existing tests only`, verify the tests were unchanged and cite only observed commands and results. Report missing coverage; unresolved failures prevent an unqualified success claim. A `direct` Ticket may complete after a nonblocking Review without claiming TDD.
- Check specification compliance, correctness, regressions, failure handling, security, privacy, test quality, and maintainability.
- Apply [all twelve Architecture and Refactoring Lenses](../references/architecture-refactoring-lenses.md) to the changed code and its relevant impact area (`REVIEW-LENSES-001`).
- Record evidence and one permitted outcome for every lens. Never use `no-finding` when evidence is missing.
- Treat this lens pass as a focused change review rather than a system-wide architecture diagnosis.
- Validate each finding with a trigger, impact, evidence, and precise location when available.
- Report actionable findings first in descending severity.
- State residual risks and unavailable evidence even when no findings exist.
- Treat review as diagnosis, not authorization to implement fixes.

## Independence labels

- Claim `independent` only when a `multi_agent` reviewer context did not implement the change and was not anchored by the implementer's conclusions.
- If isolation is unavailable or unproven, disclose why. With tools, review the raw inputs in the main context and label it `non-independent`.
- Label review `limited-evidence` when only user-supplied excerpts or artifacts are available. Identify missing evidence and do not claim a completed repository Review.
