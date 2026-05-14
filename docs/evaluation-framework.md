# Evaluation Framework

The paper proposes evaluating governed agent systems across six dimensions:

- task correctness,
- governance adherence,
- safety and risk containment,
- performance and efficiency,
- reproducibility and determinism,
- learning effectiveness.

This repository does not attempt to reproduce the full evaluation stack. The included tests instead validate the reference implementation's local invariants:

- compose schema consistency,
- approval and policy lookups,
- Agency Budget behavior,
- flow matching behavior,
- CLI output contracts.
