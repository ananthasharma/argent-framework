from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import json


@dataclass(frozen=True)
class AuditRecord:
    event_type: str
    correlation_id: str
    actor_id: str
    payload: dict[str, object]
    timestamp: str

    def to_json(self) -> str:
        return json.dumps(asdict(self), sort_keys=True)


def create_audit_record(event_type: str, correlation_id: str, actor_id: str, payload: dict[str, object]) -> AuditRecord:
    return AuditRecord(
        event_type=event_type,
        correlation_id=correlation_id,
        actor_id=actor_id,
        payload=payload,
        timestamp=datetime.now(timezone.utc).isoformat(),
    )
