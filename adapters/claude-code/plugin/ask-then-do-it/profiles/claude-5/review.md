# Claude 5 Evidence-Based Review

Core rules: REVIEW-EVIDENCE-001, REVIEW-LENSES-001, CAP-CLAIM-001

For standalone read-only requests, preserve the requested scope, depth and independence. For Full delivery, only the main agent starts Review and only after integration and combined verification within each Ticket's test authorization.

With proven `multi_agent`, automatically delegate to the Plugin's independent read-only reviewer in a fresh context that did not implement the change. The reviewer must not delegate or start another Review. Provide only the reviewer role, current Full proof, applicable instructions, Approved requirements and Specification, every in-scope Approved Ticket with its mode and test choice, the final combined diff and surrounding code, test changes and raw implementation and verification evidence. Exclude conversation history, worker conclusions, expected findings and proposed verdicts.

Claim `independent` only with proven isolation from implementation and its conclusions. With tools but no proven isolation, explain why, review the raw inputs in the main context and label it `non-independent`. This alone is not blocking. With conversation/user excerpts only, label the result `limited-evidence`, identify unread repository and unexecuted tests, and provide a safe handoff.

If delegated, wait for the reviewer to finish. The main agent must validate each finding against the evidence and integrate confirmed findings. Blocking findings prevent delivery. After authorized fixes, repeat combined verification and obtain a fresh Review under the same rules.

Check each Ticket against its Approved mode and acceptance criteria. Missing inputs are unavailable evidence, never assumed success. For `direct`, preserve `tests: skipped-by-user` on skip or legacy approvals, and never run/prescribe declined tests. For `Run existing tests only`, verify unchanged tests, cite observed results and disclose missing coverage or unresolved failures.

Check specification compliance, correctness/regression, failures, security/privacy, test quality, maintainability, and scope. Apply all twelve Architecture and Refactoring Lenses in canonical order: Duplicated Code or Policy; Long Function; Large Module or Class; Long Parameter List; Data Clumps; Primitive Obsession; Feature Envy; Divergent Change; Shotgun Surgery; Message Chains; Leaky Abstraction; Shallow Module. Give every lens exactly one evidence-backed result: `finding`, `no-finding`, `not-applicable` with reason, or `unverified` with missing evidence.

Validate each finding's trigger, impact, evidence, guard, and tight location. Rank P0, P1, P2, or P3 and report findings first. Treat Review as diagnosis, not fix authority. Emit the common Review Report envelope, independence label, lens results, verification/unavailable evidence, risks/untested areas, and completion assessment. Only the main agent routes systemic evidence to diagnostic architecture analysis.

Lite never uses this Full reviewer path; its stage retains same-context compact Review and correction approval.

A conversation-only result must not claim a completed repository Review.
