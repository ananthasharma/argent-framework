# Hybrid Operations

Argent's hybrid operations pattern separates flexible intake from deterministic execution.

## Pipeline

1. Parse and normalize the user request.
2. Enrich the context within policy and privacy boundaries.
3. Retrieve candidate flows from the approved flow library.
4. Score candidates by semantic fit, policy fit, and schema fit.
5. Request approvals when required.
6. Invoke the vetted execution flow with a structured payload.

The minimal implementation in [src/argent/hybrid.py](../src/argent/hybrid.py) focuses on steps 3 and 4 with deterministic scoring.
