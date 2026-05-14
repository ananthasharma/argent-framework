from argent.budget import AgencyBudgetTracker


def test_budget_tracker_blocks_hops_beyond_limit() -> None:
    tracker = AgencyBudgetTracker(max_hops=2)

    assert tracker.register("query", 0) is True
    assert tracker.register("neighbor", 1) is True
    assert tracker.register("too_far", 3) is False
    assert tracker.remaining_hops(1) == 1
    assert tracker.snapshot()["frontier_size"] == 2
