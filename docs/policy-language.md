# Policy Language Sketch

The paper sketches a declarative governance language that combines budgets, approvals, tool allowlists, and audit settings.

Example:

```yaml
policy_version: 0.1
policies:
  agency_budget:
    default:
      max_hops: 3
      enforce_at: [planning, tool_invocation, subagent_spawn]
  approvals:
    gates:
      - id: publish_findings
        requires: human
        risk_class: medium
  segregation_of_duties:
    rules:
      - name: no_self_approval
        constraint: approver != requester
```

The reference repository implements only a minimal subset of this model, focused on YAML loading, cross-reference validation, and approval lookup.
