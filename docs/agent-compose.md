# Agent-Compose

Agent-Compose defines teams, roles, and the policy attachments that govern each agent.

The example specification demonstrates:

- reusable role definitions,
- least-privilege tool assignment,
- per-agent concurrency limits,
- policy attachment for budgets and approvals,
- explicit approval gates and segregation constraints.

The reference loader resolves:

- agent definitions into `AgentSpec`,
- policy definitions into `PolicySpec`,
- approval gates into `ApprovalGate`.
