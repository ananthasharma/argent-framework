# Argent Metamodel

The Argent metamodel extends process-oriented orchestration with governance-first primitives for enterprise agent systems.

## Core Primitives

- Agents: humans and AI agents represented uniformly.
- Tools: external capabilities with technical and governance metadata.
- Artifacts: documents, structured payloads, and derived outputs.
- Flows: executable procedures with branching, approvals, and exception handling.
- Policies: role, approval, audit, and data-handling constraints.
- Budgets: bounded exploration constraints such as `max_hops` and timeout limits.
- Events: immutable audit records with correlation identifiers.
- Approvals: explicit human oversight gates for sensitive actions.

## Execution Semantics

Argent process instances move through a bounded state machine:

- `Idle`
- `Planning`
- `AwaitingApproval`
- `Executing`
- `WaitingEvent`
- `Completed`
- `Failed`
- `Aborted`

Every transition emits structured events and is checked against active policies and the current Agency Budget.

## Key Invariants

- No self-approval.
- Segregation of duties for conflicting roles.
- Budget-bounded knowledge graph traversal.
- Trace completeness with correlation IDs and tool metadata.
- Deterministic replay under frozen configuration snapshots where feasible.
