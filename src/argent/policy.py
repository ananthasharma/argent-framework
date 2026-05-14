from __future__ import annotations

from .compose import AgentComposeBundle, ToolComposeBundle
from .metamodel import FlowSpec


def tool_allowed(tool_id: str, agent_id: str, tool_bundle: ToolComposeBundle, agent_bundle: AgentComposeBundle) -> bool:
    agent = agent_bundle.agents[agent_id]
    return tool_id in agent.tools and tool_id in tool_bundle.tools


def role_allowed(flow: FlowSpec, actor_role: str) -> bool:
    return not flow.allowed_roles or actor_role in flow.allowed_roles


def approvals_required(flow: FlowSpec, agent_bundle: AgentComposeBundle) -> tuple[str, ...]:
    return tuple(approval for approval in flow.approvals if approval in agent_bundle.approval_gates)


def no_self_approval(requester_id: str, approver_id: str) -> bool:
    return requester_id != approver_id
