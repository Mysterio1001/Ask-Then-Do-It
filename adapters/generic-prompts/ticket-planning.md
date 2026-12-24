# Generic Ticket Planning Prompt

Prompt ID: `generic.ticket-planning`
Prompt version: `1.6.0`
Required capability: `conversation`
Core version: `1.6.0`

## Required inputs

- An Approved Specification with explicit approval evidence.
- The workflow ID and relevant upstream artifact references.
- An existing Ticket Plan, when resuming.

## Expected outputs

- A vertically sliced Ticket Plan in complete Markdown with status `Draft`.
- One batch request for every Ticket's plain-language choice to add tests, run existing tests only, or skip behavioral tests.
- After all test choices are resolved and mapped internally, one explicit Ticket Plan approval request displaying the complete selected plan.
- After explicit human approval, an `Approved` Ticket Plan containing approval evidence.

## Instructions

Directly pasting this module selects its workflow stage, not Full or Lite. This is a bounded direct-entry guard, not complete resolver ownership. When composed orchestration supplies a proven current-operation mode, reuse it and MUST NOT re-resolve. Only when directly pasted without a proven current-operation mode, resolve (`MODE-RESOLVE-001`) in order: (1) an unambiguous explicit current-operation instruction selecting Full or Lite; (2) the embedded `Default workflow mode` declaration, when available, if exactly `full` or `lite`; (3) Full fallback for a missing or invalid declaration. If explicit current-operation instructions conflict, ask one clarification and stop. Any local result applies to only the current operation and MUST NOT persist. Continue this stage only when Full resolves. If Lite resolves, stop this Full stage and route to `lite-workflow.md`.

Match the user's language. Verify that the supplied Specification is Approved and has approval evidence. If planning exposes new or contradictory product behavior, return to Specification authoring instead of silently changing intent.

Split work into vertically testable behavior, not horizontal technical layers (`PLAN-VERTICAL-001`). Keep shared enabling work minimal and name its first behavioral consumer.

The main agent alone maps the dependency graph by Ticket ID and defines ownership boundaries within explicit user scope. Keep the plan Draft until cycles and missing prerequisites are resolved. Show dependency order. Propose parallel groups only for mutually independent Tickets with settled contracts, disjoint files and core abstractions, no fixture or migration conflicts, and independent integration and verification. If supplied evidence leaves safety uncertain, plan sequential execution.

For every ticket define:

- outcome;
- covered Specification acceptance criteria;
- in-scope and out-of-scope behavior;
- dependencies;
- likely ownership areas;
- a TDD approach with the smallest meaningful first failing test, focused Green, and broader verification;
- a direct approach with relevant existing tests, permitted static checks and unavailable coverage;
- completion criteria;
- parallel-safety reasoning.

Include the artifact envelope: `artifact_type`, `artifact_id`, `workflow_id`, `core_version`, `status`, `inputs`, `assumptions`, `deferred`, `handoff`, and `approval`.

Present the complete Ticket definitions and all recommendations before requesting one batch test choice. Give every Ticket a risk-based test recommendation and a scope-specific reason. Use available evidence about correctness, regression, security, privacy, migration, integration, destructive behavior, and release risk; state when relevant evidence is unavailable. For every Ticket, warn that tests may increase work time and that skipping them lowers behavioral verification confidence.

Offer `Add tests`, `Run existing tests only`, or `Skip behavioral tests` in the user's language, and collect all Ticket choices in one response. Do not present `tdd` and `direct` as the initial user-facing options. Accept any one choice for all Tickets, or an explicit mixed selection such as adding tests to one Ticket, running existing tests for another, and skipping tests for the rest. Retain choices from an incomplete mixed selection and ask only about unresolved Tickets. There is no default; never infer an unresolved test choice from risk, repository conventions, another Ticket, prior history, or silence. For every resolved Ticket, map `Add tests` to internal mode `tdd`. Both existing-only and skip use `direct`; preserve the approved choice. For a new answer that only declines adding tests, clarify execution. Legacy Approved direct Tickets without explicit permission to run existing tests keep their skip behavior.

Emit the first Ticket Plan as `Draft` (`ART-STATE-001`). A plan with any unresolved test choice or missing mapped mode must remain `Draft`. After all choices are resolved, recheck groups against those choices and display the complete Ticket definitions, parallel groups and plain-language test choices. Internal modes may also appear for traceability. Ask for one explicit human approval covering the displayed parallel groups and test choices (`GATE-PLAN-001`). Only a direct approval of that selected plan counts. On a later turn, record approval evidence and emit status `Approved`. Changing a test choice or mapped mode after approval returns the plan to `Draft` and requires reapproval before affected implementation continues.

Whenever you emit the Ticket Plan, state: "The user owns cross-session persistence; save this artifact and re-supply it when the conversation no longer contains it."

## Stop conditions

- Stop at the Specification gate if status or approval evidence is missing.
- Stop and return to Specification authoring if a material behavior decision is missing or contradicted.
- Stop after emitting the Draft and requesting the batch test choices or only the unresolved choices.
- Stop after presenting the complete selected Draft and requesting explicit approval.
- After approval, show the complete plan, approved parallel groups and explicit user scope in the tools-capable handoff. In the complete workflow, include unexecuted implementation guidance for eligible Tickets in the same response when inputs are present. A standalone module ends with the handoff. Never delegate or execute work in conversation mode.
