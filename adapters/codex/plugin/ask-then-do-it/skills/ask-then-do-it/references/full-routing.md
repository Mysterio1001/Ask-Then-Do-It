# Full Routing Workflow

This reference applies only after the top-level mode is proven `full`.

## Decide whether to orchestrate

This section and the remaining stage-routing sections apply to the resolved Full mode.

Use the gated Full workflow when the request is ambiguous, consequential, cross-cutting, architectural, or explicitly invokes this skill. For a small and fully specified software change, the legacy lightweight path is an explicitly resolved-Full subpath: explain briefly that it applies and handle the change normally unless the user explicitly requests the gated workflow. This subpath is not a third top-level mode and never applies after Lite is selected.

## Honor explicit user control

Honor an explicit user selection of `$ask-requirements`, `$ask-with-docs`, `$write-spec`, `$plan-tickets`, `$implement-tdd`, `$implement-direct`, `$review-code`, or `$improve-architecture` over automatic routing (`ROUTE-USER-001`). Preserve every capability, safety, and approval gate; direct selection cannot bypass a missing prerequisite or a conflicting Approved Ticket mode.

Do not require the user to know Skill names. Route a natural-language request by intent when the evidence is sufficient.

## Choose the requirement mode

Use `$ask-requirements` for a fresh, self-contained requirement unless the user selects another mode. Select `$ask-with-docs` automatically when:

- A Project Knowledge Base already exists.
- The requested work changes an existing system.
- The discussion is likely to introduce durable project knowledge.

Before automatic selection, state a brief reason (`ROUTE-DOCS-001`). If the user explicitly chooses normal or documented interrogation, follow that choice.

## Discover the current stage

Perform focused, read-only reconnaissance:

1. Read applicable instruction files and repository documentation.
2. Inspect the project structure, relevant code and tests, current version-control state, and existing spec or plan conventions.
3. Locate artifacts for the requested feature.
4. Determine the first unmet condition in this order:

| Evidence | Next action |
| --- | --- |
| Important decisions remain ambiguous | Choose the requirement mode, then invoke `$ask-requirements` or `$ask-with-docs` |
| An accepted Architecture Improvement Report proposes unplanned change | Invoke `$write-spec` and preserve the report as input |
| Consensus exists but no specification exists | Invoke `$write-spec` |
| Specification is draft or disputed | Present or revise it and obtain approval |
| Approved specification exists but no ticket plan exists | Invoke `$plan-tickets` |
| Ticket plan is draft or disputed | Present or revise it and obtain approval |
| Approved Tickets remain in scope | Coordinate tickets below, respecting each Approved mode |
| Scoped implementation integrated and verified | Invoke `$review-code` |
| Review contains systemic architecture evidence | Invoke `$improve-architecture` for diagnosis only |
| Review has no blocking findings and verification passes | Hand off the completed result |

Do not force users to replay completed stages. Verify that an existing artifact is relevant, internally consistent, and explicitly approved before relying on it.

## Route implementation modes

- Ticket Planning collects all plain-language test choices in one batch and maps adding tests to `tdd` and both running existing tests only and skipping behavioral tests to `direct`; never ask the user to choose those internal names as the initial decision.
- Route an eligible Approved `tdd` Ticket to `$implement-tdd`.
- Route an eligible Approved `direct` Ticket to `$implement-direct`.
- Do not infer a default implementation mode from silence, repository conventions, risk, another Ticket, or earlier history.
- Return a missing, unknown, conflicting, or changed mode to `$plan-tickets`; changing an Approved mode returns the plan to `Draft` and requires reapproval.
- Preserve the selected mode in implementation evidence and `$review-code` handoff.

## Route architecture diagnosis

Invoke `$improve-architecture` for a direct architecture request, systemic review evidence, completion of a related Ticket group, or an approaching release milestone. Announce the evidence and reason before an automatic route.

Do not run architecture diagnosis after every Ticket. Keep local review findings in `$review-code`; route only cross-module or systemic evidence. An accepted Architecture Improvement Report returns to `$write-spec`, never directly to planning or implementation.

## Synchronize project knowledge

When an Approved or accepted artifact introduces, changes, supersedes, or resolves durable facts, propose a Knowledge Base Change Summary through `$ask-with-docs` rules. Show additions, modifications, and removals and bind approval only to the displayed changes. Do not invent a knowledge update when the artifact adds no durable fact.

## Enforce the gates

At each gate:

1. Lead with the proposed outcome and material tradeoffs.
2. Request explicit approval.
3. Record approval in the artifact by changing its status from `Draft` to `Approved`.
4. Continue only after the status and conversation agree.

Treat silence, an unrelated reply, or previous approval of another artifact as no approval.

## Coordinate tickets

The main agent alone schedules, accepts, integrates and verifies work. Start only for Full implementation in the user's requested scope after Specification and Ticket Plan approval. Track each Ticket ID, prerequisites, state, owner and evidence. Keep one active owner per Ticket. Release dependents only after checking the actual diff, scope, acceptance criteria and authorized results, then integrating the prerequisite.

Before every scheduling decision, process failures and conflicts. Block dependents of failed or disputed Tickets. On conflict or scope drift, pause affected work. Confirm affected workers have stopped, inspect partial edits and preserve unrelated changes before retry, reassignment or local takeover. If delegation fails, reconcile started work and fall back to sequential execution. Return invalid approvals, cycles or missing prerequisites to the earliest affected gate.

For local and delegated work, derive allowed checks from all Approved test choices before execution, including legacy skips. Pass only the applicable limits to each worker. Split or defer checks that could run declined tests. Never mark a required check complete without evidence.

On entry and after each result, select pending Tickets with integrated prerequisites in plan order. Prefer the first ready parallel group. Parallel work must fit an approved group with settled contracts, disjoint files and core abstractions, independent verification and no fixture or migration conflicts. Recheck against active workers and the current tree. Count only mutually compatible work. If safety is uncertain or unapproved, admit one Ticket alone when idle.

Use the first matching row. Ready counts selected Tickets, Active counts running workers and Free counts usable isolated worker slots capped at three minus Active. Free is zero unless the host permits isolated implementation workers under proven `multi_agent`. A reviewer alone is insufficient. A plus sign gives a lower bound and * matches any count.

| Ready | Active | Free | Action |
| --- | --- | --- | --- |
| 0 | 0 | * | reconcile |
| 2+ | 0 | 2+ | dispatch |
| * | 0 | * | local |
| 0 | 1+ | * | wait |
| * | 1+ | 0 | wait |
| * | 1+ | * | dispatch |

- **dispatch** — automatically use the host subagent tool to start one fresh worker per selected Ticket up to Free, without asking again. Load `$implement-tdd` or `$implement-direct` per Approved mode. Send only its role, current Full proof, instructions, Approved Ticket, relevant Specification, approval and prerequisite evidence, ownership, mode, test choice and allowed checks. Workers return local evidence and blockers, then stop. No nested delegation.
- **local** — the main agent implements one Ticket with tools. Conversation-only hosts describe the handoff and stop.
- **wait** — await one result, then reassess immediately without waiting for the batch.
- **reconcile** — proceed to verification only when all scoped Tickets are integrated. Otherwise resolve or report blockers. Never spin or treat stalled work as complete.

After integration the main agent runs combined verification within each Ticket's test authorization. Exclude declined tests. Split checks or disclose unavailable coverage. On failure, reopen affected work and invalidate dependent results before retrying. On success, send the final diff and raw evidence to `$review-code`, using a fresh read-only reviewer where supported. Report actual assignments, fallback reasons and gaps.

## Finish

Report the delivered behavior, approved artifacts, tickets completed, test evidence, review outcome, residual risks, and any intentionally deferred work. Do not claim completion while required verification or blocking review findings remain.
