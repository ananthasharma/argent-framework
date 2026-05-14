from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class AgencyBudgetTracker:
    max_hops: int
    frontier: set[str] = field(default_factory=set)
    visited_hops: dict[str, int] = field(default_factory=dict)

    def can_dereference(self, hop_count: int) -> bool:
        return hop_count <= self.max_hops

    def register(self, node_id: str, hop_count: int) -> bool:
        if not self.can_dereference(hop_count):
            return False
        existing = self.visited_hops.get(node_id)
        if existing is None or hop_count < existing:
            self.visited_hops[node_id] = hop_count
        self.frontier.add(node_id)
        return True

    def remaining_hops(self, hop_count: int) -> int:
        return max(0, self.max_hops - hop_count)

    def snapshot(self) -> dict[str, object]:
        return {
            "max_hops": self.max_hops,
            "frontier_size": len(self.frontier),
            "visited": dict(sorted(self.visited_hops.items())),
        }
