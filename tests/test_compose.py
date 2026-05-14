from argent.compose import load_agent_compose, load_flow_library, load_tool_compose, validate_bundles


def test_example_compose_bundles_validate() -> None:
    tools = load_tool_compose("examples/tool-compose.yaml")
    agents = load_agent_compose("examples/agent-compose.yaml")
    flows = load_flow_library("examples/flow-library.yaml")

    report = validate_bundles(tools, agents, flows)

    assert report.is_valid is True
    assert report.errors == ()
    assert len(tools.tools) == 3
    assert len(agents.approval_gates) == 3
    assert len(flows.flows) == 3
