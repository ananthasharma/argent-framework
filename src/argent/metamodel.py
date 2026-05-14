from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class RateLimit:
    rpm: int | None = None
    burst: int | None = None
    concurrent: int | None = None


@dataclass(frozen=True)
class AgencyBudget:
    max_hops: int
    timeout: int | None = None


@dataclass(frozen=True)
class ToolSpec:
    tool_id: str
    kind: str
    description: str
    auth: str = "none"
    spec: str | None = None
    endpoint: str | None = None
    dataclass: str = "public"
    compliance: tuple[str, ...] = ()
    redact: tuple[str, ...] = ()
    requires_approval: bool = False
    rate_limit: RateLimit = field(default_factory=RateLimit)


@dataclass(frozen=True)
class ApprovalGate:
    gate_id: str
    requires: str
    risk_class: str


@dataclass(frozen=True)
class PolicySpec:
    name: str
    agency_budget: AgencyBudget | None = None
    approvals: tuple[str, ...] = ()
    segregation_of_duties: str | None = None
    audit_level: str | None = None
    data_retention: str | None = None


@dataclass(frozen=True)
class AgentSpec:
    agent_id: str
    role: str
    tools: tuple[str, ...]
    policies: tuple[str, ...]
    description: str = ""
    max_concurrent: int = 1
    segregation_constraints: tuple[str, ...] = ()


@dataclass(frozen=True)
class FlowInput:
    name: str
    required: bool = True
    field_type: str = "string"
    description: str = ""


@dataclass(frozen=True)
class FlowSpec:
    flow_id: str
    name: str
    description: str
    allowed_roles: tuple[str, ...]
    required_inputs: tuple[FlowInput, ...]
    approvals: tuple[str, ...] = ()
    risk_class: str = "low"
    aliases: tuple[str, ...] = ()
    outputs: tuple[str, ...] = ()


@dataclass(frozen=True)
class AuditEvent:
    event_type: str
    correlation_id: str
    actor_id: str
    detail: dict[str, object]
