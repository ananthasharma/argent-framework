from argent.compose import load_agent_compose, load_flow_library
from argent.hybrid import IntentRequest, match_intent


def test_match_intent_prefers_governed_trading_flow() -> None:
    flow_library = load_flow_library("examples/flow-library.yaml")
    agent_bundle = load_agent_compose("examples/agent-compose.yaml")

    match = match_intent(
        IntentRequest(
            request="Sell 100 shares of GOOG ASAP.",
            actor_id="trading_agent",
            actor_role="trader",
            fields={
                "action": "SELL",
                "ticker": "GOOG",
                "quantity": 100,
                "account_id": "74829A",
            },
        ),
        flow_library,
        agent_bundle,
    )

    assert match is not None
    assert match.flow_id == "execute_stock_trade"
    assert match.required_approvals == ("trade_execution",)
    assert match.missing_fields == ()
