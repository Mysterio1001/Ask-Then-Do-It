---
name: plan-tickets
description: Split an approved software specification into small, dependency-aware, vertically testable implementation tickets and manage the plan approval gate. Use when the user asks to plan an approved feature, create tickets from a spec, identify safe parallel work, or resume planning from an existing approved specification. Do not plan against an unapproved or contradictory spec.
---

# Plan Tickets

Create independently understandable slices that produce verifiable behavior and preserve the user's test-time choice.

<!-- Maintainer note: Vertical slices shorten the feedback loop and expose wrong foundational decisions before they infect the whole implementation. -->

Match user-facing communication and generated artifacts to the user's language when discoverable.

## Resolve the top-level mode before this stage

Direct selection of this Skill chooses this Full-workflow stage, not top-level `full`. Before stage behavior, require a current-operation mode proof from `$ask-then-do-it`; never persist or reuse mode.

- Missing proof: stop and delegate to `$ask-then-do-it`.
- Proven `lite`: stop this Full stage and route to the Lite workflow.
- Proven `full`: continue with this stage's prerequisites and gates.

## Check prerequisites

- Require a relevant specification marked `Approved` and confirm it still matches the user's request.
- Read applicable repository instructions, architecture, tests, and current changes.
- Return to `$write-spec` when the plan would require new behavior or contradict the approved contract.
- Do not modify implementation code while planning.

## Choose the artifact

Follow the repository's existing planning convention. If none exists, use `docs/plans/<feature-name>.md`, matching the specification's feature name.

## Use the portable artifact contract

Before creating or emitting a Ticket Plan, read the [portable artifact contract](../ask-then-do-it/references/artifact-contract.md) completely. Use it for the common envelope, `approval` evidence, and status transition; preserve those values when revising an existing artifact. If it is missing or unreadable, stop before artifact creation and leave the handoff pending.

## Slice vertically

Make each ticket deliver a behavior that can be demonstrated or verified through a public boundary. Include necessary data, backend, frontend, migration, and test work in the same ticket when they jointly deliver that slice.

Avoid plans such as "build all database tables," then "build all APIs," then "build all screens." If a shared enabling change is unavoidable, keep it minimal, name its first consumer, and make its verification explicit.

## Define every ticket

Include:

- Outcome and approved acceptance criteria covered.
- In-scope and explicitly out-of-scope behavior.
- Dependencies and ordering constraints.
- Likely files or architectural areas, without prescribing speculative code.
- A TDD approach with the first failing test, focused Green, and broader verification.
- A direct approach covering relevant existing tests, permitted static validation, and coverage that would remain unavailable.
- Completion criteria.
- Parallel safety: `Yes` or `No`, with a concrete reason and ownership boundary.

Keep tickets small enough for one agent to complete with the relevant context, but do not split a coherent behavior merely to make the list longer.

## Recommend tests and collect choices in one batch

- Present the complete Ticket definitions and all recommendations before requesting one batch test choice.
- Give every Ticket a risk-based test recommendation and a scope-specific reason. Use available evidence about correctness, regression, security, privacy, migration, integration, destructive behavior, and release risk; state when relevant evidence is unavailable.
- For every Ticket, warn that tests may increase work time and that skipping them lowers behavioral verification confidence.
- Offer `Add tests`, `Run existing tests only`, or `Skip behavioral tests` in the user's language, and collect all Ticket choices in a single response. Do not present `tdd` and `direct` as the initial user-facing options.
- Accept any one choice for all Tickets, or an explicit mixed selection such as adding tests to one Ticket, running existing tests for another, and skipping tests for the rest.
- Retain choices from an incomplete mixed selection and ask only about unresolved Tickets.
- There is no default. Do not infer an unresolved test choice from risk, repository conventions, another Ticket, prior history, or silence.
- For every resolved Ticket, map `Add tests` to internal mode `tdd`. Both existing-only and skip use `direct`; preserve the approved choice. For a new answer that only declines adding tests, clarify execution. Legacy Approved direct Tickets without explicit permission to run existing tests keep their skip behavior.
- Display all plain-language test choices before requesting approval. Internal modes may also be shown for traceability, but the user must not need to understand them. A plan with any unresolved choice or missing mapped mode must remain `Draft`.

## Analyze parallel work

The main agent alone maps the dependency graph by Ticket ID and defines ownership boundaries within explicit user scope. Keep the plan Draft until cycles and missing prerequisites are resolved.

Show dependency order. Propose parallel groups only for mutually independent Tickets with settled contracts, disjoint files and core abstractions, no fixture or migration conflicts, and independent integration and verification. Confirm shared contracts are approved. When any condition is uncertain, mark the tickets sequential.

## Run the plan gate

1. Save the plan with `Status: Draft` and link the approved specification.
2. Present the complete Ticket definitions, dependency order, vertical outcomes, and proposed parallel groups.
3. Present every recommendation, then collect all plain-language test choices in one batch. Accept a single choice for all Tickets or an explicit mixed selection; ask only about unresolved Tickets when necessary.
4. Map each resolved choice to its internal mode. Recheck groups against those choices. Present the complete Ticket definitions, groups and test choices, then ask the user to approve or revise the plan. One approval covers the displayed parallel groups and test choices.
5. After explicit approval, set `Status: Approved` and preserve both the test choices and mapped modes.
6. Pass the complete Approved plan and explicit user scope to the main agent's scheduler. Leave dispatch to `$ask-then-do-it`.

Do not invoke `$implement-tdd` or `$implement-direct` before the plan is approved. Changing a test choice or mapped mode after approval returns the plan to `Draft` and requires reapproval before affected implementation continues.
