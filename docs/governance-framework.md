# Governance Framework

Argent separates governance concerns into explicit, testable primitives instead of burying them inside prompts or opaque orchestrator logic.

## Mechanisms

- Agency Budget to constrain exploratory reasoning.
- Approval gates for sensitive actions.
- Segregation of duties for conflicting roles.
- Tool governance by allowlist and data class.
- Structured audit events for trace completeness.

## Verification Modes

- Design-time checks validate schema integrity and reference consistency.
- Runtime checks guard tool usage, role eligibility, approvals, and budget overruns.
- Post-run audits inspect trace completeness, policy exceptions, and recovery outcomes.
