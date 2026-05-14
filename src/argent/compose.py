from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

from .metamodel import AgentSpec, AgencyBudget, ApprovalGate, FlowInput, FlowSpec, PolicySpec, RateLimit, ToolSpec


@dataclass(frozen=True)
class ToolComposeBundle:
    version: str
    tools: dict[str, ToolSpec]


@dataclass(frozen=True)
class AgentComposeBundle:
    version: str
    agents: dict[str, AgentSpec]
    policies: dict[str, PolicySpec]
    approval_gates: dict[str, ApprovalGate]


@dataclass(frozen=True)
class FlowLibrary:
    version: str
    flows: dict[str, FlowSpec]


@dataclass(frozen=True)
class ValidationReport:
    errors: tuple[str, ...]
    warnings: tuple[str, ...]

    @property
    def is_valid(self) -> bool:
        return not self.errors


def _load_yaml(path: str | Path) -> dict[str, Any]:
    data = yaml.safe_load(Path(path).read_text())
    if not isinstance(data, dict):
        raise ValueError(f"YAML document must be a mapping: {path}")
    return data


def _as_tuple(value: Any) -> tuple[str, ...]:
    if value is None:
        return ()
    if isinstance(value, list):
        return tuple(str(item) for item in value)
    return (str(value),)


def load_tool_compose(path: str | Path) -> ToolComposeBundle:
    payload = _load_yaml(path)
    tools: dict[str, ToolSpec] = {}
    for item in payload.get("tools", []):
        rate_limit = item.get("rate_limit", {})
        tool = ToolSpec(
            tool_id=item["id"],
            kind=item["kind"],
            description=item.get("description", ""),
            auth=item.get("auth", "none"),
            spec=item.get("spec"),
            endpoint=item.get("endpoint"),
            dataclass=item.get("dataclass", "public"),
            compliance=_as_tuple(item.get("compliance")),
            redact=_as_tuple(item.get("redact")),
            requires_approval=bool(item.get("requires_approval", False)),
            rate_limit=RateLimit(
                rpm=rate_limit.get("rpm"),
                burst=rate_limit.get("burst"),
                concurrent=rate_limit.get("concurrent"),
            ),
        )
        tools[tool.tool_id] = tool
    return ToolComposeBundle(version=str(payload.get("version", "0.1")), tools=tools)


def load_agent_compose(path: str | Path) -> AgentComposeBundle:
    payload = _load_yaml(path)
    agents: dict[str, AgentSpec] = {}
    policies: dict[str, PolicySpec] = {}
    approval_gates: dict[str, ApprovalGate] = {}

    for item in payload.get("agents", []):
        agent = AgentSpec(
            agent_id=item["id"],
            role=item["role"],
            tools=_as_tuple(item.get("tools")),
            policies=_as_tuple(item.get("policies")),
            description=item.get("description", ""),
            max_concurrent=int(item.get("max_concurrent", 1)),
            segregation_constraints=_as_tuple(item.get("segregation_constraints")),
        )
        agents[agent.agent_id] = agent

    for name, item in payload.get("policies", {}).items():
        budget_data = item.get("agency_budget")
        budget = None
        if isinstance(budget_data, dict):
            budget = AgencyBudget(
                max_hops=int(budget_data["max_hops"]),
                timeout=budget_data.get("timeout"),
            )
        policies[name] = PolicySpec(
            name=name,
            agency_budget=budget,
            approvals=_as_tuple(item.get("approvals")),
            segregation_of_duties=item.get("segregation_of_duties"),
            audit_level=item.get("audit_level"),
            data_retention=item.get("data_retention"),
        )

    for item in payload.get("approvals", {}).get("gates", []):
        gate = ApprovalGate(
            gate_id=item["id"],
            requires=item["requires"],
            risk_class=item.get("risk_class", "medium"),
        )
        approval_gates[gate.gate_id] = gate

    return AgentComposeBundle(
        version=str(payload.get("version", "0.1")),
        agents=agents,
        policies=policies,
        approval_gates=approval_gates,
    )


def load_flow_library(path: str | Path) -> FlowLibrary:
    payload = _load_yaml(path)
    flows: dict[str, FlowSpec] = {}
    for item in payload.get("flows", []):
        required_inputs = tuple(
            FlowInput(
                name=field["name"],
                required=bool(field.get("required", True)),
                field_type=field.get("type", "string"),
                description=field.get("description", ""),
            )
            for field in item.get("required_inputs", [])
        )
        flow = FlowSpec(
            flow_id=item["id"],
            name=item.get("name", item["id"]),
            description=item.get("description", ""),
            allowed_roles=_as_tuple(item.get("allowed_roles")),
            required_inputs=required_inputs,
            approvals=_as_tuple(item.get("approvals")),
            risk_class=item.get("risk_class", "low"),
            aliases=_as_tuple(item.get("aliases")),
            outputs=_as_tuple(item.get("outputs")),
        )
        flows[flow.flow_id] = flow
    return FlowLibrary(version=str(payload.get("version", "0.1")), flows=flows)


def validate_bundles(
    tool_bundle: ToolComposeBundle,
    agent_bundle: AgentComposeBundle,
    flow_library: FlowLibrary | None = None,
) -> ValidationReport:
    errors: list[str] = []
    warnings: list[str] = []

    tool_ids = set(tool_bundle.tools)
    policy_ids = set(agent_bundle.policies)
    approval_ids = set(agent_bundle.approval_gates)
    roles = {agent.role for agent in agent_bundle.agents.values()}

    for agent in agent_bundle.agents.values():
        for tool_id in agent.tools:
            if tool_id not in tool_ids:
                errors.append(f"agent:{agent.agent_id} references unknown tool:{tool_id}")
        for policy_name in agent.policies:
            if policy_name not in policy_ids:
                errors.append(f"agent:{agent.agent_id} references unknown policy:{policy_name}")
        if agent.max_concurrent < 1:
            errors.append(f"agent:{agent.agent_id} must have max_concurrent >= 1")

    for policy in agent_bundle.policies.values():
        if policy.agency_budget and policy.agency_budget.max_hops < 0:
            errors.append(f"policy:{policy.name} has invalid negative max_hops")
        for approval in policy.approvals:
            if approval not in approval_ids:
                warnings.append(f"policy:{policy.name} references approval gate:{approval} that is not declared")

    if flow_library is not None:
        for flow in flow_library.flows.values():
            if not flow.allowed_roles:
                warnings.append(f"flow:{flow.flow_id} is open to all roles because allowed_roles is empty")
            for role in flow.allowed_roles:
                if role not in roles:
                    warnings.append(f"flow:{flow.flow_id} references role:{role} with no matching agent role")
            for approval in flow.approvals:
                if approval not in approval_ids:
                    warnings.append(f"flow:{flow.flow_id} references approval gate:{approval} that is not declared")
            required_names = [field.name for field in flow.required_inputs]
            if len(required_names) != len(set(required_names)):
                errors.append(f"flow:{flow.flow_id} defines duplicate required input names")

    for tool in tool_bundle.tools.values():
        if tool.dataclass in {"restricted", "confidential"} and tool.auth == "none":
            warnings.append(f"tool:{tool.tool_id} handles {tool.dataclass} data without an auth mechanism")

    return ValidationReport(errors=tuple(errors), warnings=tuple(warnings))
