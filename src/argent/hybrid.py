from __future__ import annotations

from dataclasses import dataclass
import re

from .compose import AgentComposeBundle, FlowLibrary
from .metamodel import FlowSpec
from .policy import approvals_required, role_allowed


@dataclass(frozen=True)
class IntentRequest:
    request: str
    actor_id: str
    actor_role: str
    fields: dict[str, object]


@dataclass(frozen=True)
class FlowMatch:
    flow_id: str
    semantic_score: float
    policy_score: float
    schema_score: float
    overall_score: float
    missing_fields: tuple[str, ...]
    required_approvals: tuple[str, ...]


def _tokenize(text: str) -> set[str]:
    return set(re.findall(r"[A-Za-z0-9_]+", text.lower()))


def _semantic_score(intent: IntentRequest, flow: FlowSpec) -> float:
    request_tokens = _tokenize(intent.request)
    flow_tokens = _tokenize(" ".join((flow.name, flow.description, *flow.aliases)))
    if not request_tokens:
        return 0.0
    overlap = request_tokens & flow_tokens
    return len(overlap) / len(request_tokens)


def _schema_score(intent: IntentRequest, flow: FlowSpec) -> tuple[float, tuple[str, ...]]:
    missing = tuple(
        field.name
        for field in flow.required_inputs
        if field.required and field.name not in intent.fields
    )
    if not flow.required_inputs:
        return 1.0, ()
    satisfied = len(flow.required_inputs) - len(missing)
    return satisfied / len(flow.required_inputs), missing


def match_intent(
    intent: IntentRequest,
    flow_library: FlowLibrary,
    agent_bundle: AgentComposeBundle,
) -> FlowMatch | None:
    best_match: FlowMatch | None = None
    for flow in flow_library.flows.values():
        semantic_score = _semantic_score(intent, flow)
        schema_score, missing = _schema_score(intent, flow)
        policy_score = 1.0 if role_allowed(flow, intent.actor_role) else 0.0
        overall_score = 0.50 * semantic_score + 0.30 * schema_score + 0.20 * policy_score
        candidate = FlowMatch(
            flow_id=flow.flow_id,
            semantic_score=semantic_score,
            policy_score=policy_score,
            schema_score=schema_score,
            overall_score=overall_score,
            missing_fields=missing,
            required_approvals=approvals_required(flow, agent_bundle),
        )
        if best_match is None or candidate.overall_score > best_match.overall_score:
            best_match = candidate
    return best_match
