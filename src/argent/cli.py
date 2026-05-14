from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from .compose import load_agent_compose, load_flow_library, load_tool_compose, validate_bundles
from .hybrid import IntentRequest, match_intent


def _read_json(path: str) -> dict[str, Any]:
    return json.loads(Path(path).read_text())


def _validate_command(args: argparse.Namespace) -> int:
    tool_bundle = load_tool_compose(args.tool_compose)
    agent_bundle = load_agent_compose(args.agent_compose)
    flow_library = load_flow_library(args.flow_library) if args.flow_library else None
    report = validate_bundles(tool_bundle, agent_bundle, flow_library)

    output: dict[str, Any] = {
        "valid": report.is_valid,
        "counts": {
            "tools": len(tool_bundle.tools),
            "agents": len(agent_bundle.agents),
            "policies": len(agent_bundle.policies),
            "approval_gates": len(agent_bundle.approval_gates),
            "flows": len(flow_library.flows) if flow_library else 0,
        },
        "errors": list(report.errors),
        "warnings": list(report.warnings),
    }
    print(json.dumps(output, indent=2 if args.pretty else None, sort_keys=True))
    return 0 if report.is_valid else 1


def _match_command(args: argparse.Namespace) -> int:
    payload = _read_json(args.input)
    flow_library = load_flow_library(args.flow_library)
    agent_bundle = load_agent_compose(args.agent_compose) if args.agent_compose else load_agent_compose(
        Path(args.flow_library).parent / "agent-compose.yaml"
    )
    match = match_intent(
        IntentRequest(
            request=payload["request"],
            actor_id=payload.get("actor_id", "user_local"),
            actor_role=payload.get("actor_role", "request_handler"),
            fields=payload.get("fields", {}),
        ),
        flow_library=flow_library,
        agent_bundle=agent_bundle,
    )
    if match is None:
        print(json.dumps({"match": None}))
        return 1

    output = {
        "match": {
            "flow_id": match.flow_id,
            "semantic_score": match.semantic_score,
            "policy_score": match.policy_score,
            "schema_score": match.schema_score,
            "overall_score": match.overall_score,
            "missing_fields": list(match.missing_fields),
            "required_approvals": list(match.required_approvals),
        }
    }
    print(json.dumps(output, indent=2 if args.pretty else None, sort_keys=True))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="argent", description="Argent Framework reference CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    validate_parser = subparsers.add_parser(
        "validate",
        help="Validate Tool-Compose, Agent-Compose, and optional flow library specifications",
    )
    validate_parser.add_argument("tool_compose", help="Path to the Tool-Compose YAML file")
    validate_parser.add_argument("agent_compose", help="Path to the Agent-Compose YAML file")
    validate_parser.add_argument("--flow-library", help="Optional path to a flow library YAML file")
    validate_parser.add_argument("--pretty", action="store_true", help="Pretty-print the JSON response")
    validate_parser.set_defaults(handler=_validate_command)

    match_parser = subparsers.add_parser(
        "match",
        help="Match a structured intent JSON file to a flow library",
    )
    match_parser.add_argument("input", help="Path to the JSON intent file")
    match_parser.add_argument("flow_library", help="Path to the flow library YAML file")
    match_parser.add_argument("--agent-compose", help="Path to the Agent-Compose YAML file")
    match_parser.add_argument("--pretty", action="store_true", help="Pretty-print the JSON response")
    match_parser.set_defaults(handler=_match_command)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.handler(args)


if __name__ == "__main__":
    raise SystemExit(main())
