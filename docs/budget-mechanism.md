# Agency Budget

The Agency Budget constrains exploratory reasoning by limiting how far execution may traverse from the query-centered context.

The reference tracker in [src/argent/budget.py](../src/argent/budget.py) supports:

- hop-bound checks,
- node registration,
- frontier snapshots,
- remaining-hop introspection.

This is intentionally lightweight. It is a baseline for richer graph-backed enforcement and telemetry.
