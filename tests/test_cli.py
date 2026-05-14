import json

from argent.cli import main


def test_cli_validate_outputs_counts(capsys) -> None:
    exit_code = main(
        [
            "validate",
            "examples/tool-compose.yaml",
            "examples/agent-compose.yaml",
            "--flow-library",
            "examples/flow-library.yaml",
            "--pretty",
        ]
    )

    captured = capsys.readouterr()
    payload = json.loads(captured.out)

    assert exit_code == 0
    assert payload["valid"] is True
    assert payload["counts"]["flows"] == 3


def test_cli_match_outputs_best_flow(capsys) -> None:
    exit_code = main(
        [
            "match",
            "examples/sample-intent.json",
            "examples/flow-library.yaml",
            "--agent-compose",
            "examples/agent-compose.yaml",
            "--pretty",
        ]
    )

    captured = capsys.readouterr()
    payload = json.loads(captured.out)

    assert exit_code == 0
    assert payload["match"]["flow_id"] == "execute_stock_trade"
    assert payload["match"]["required_approvals"] == ["trade_execution"]