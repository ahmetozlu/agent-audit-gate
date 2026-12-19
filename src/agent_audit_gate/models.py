from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from typing import Any
import uuid


@dataclass
class AuditRecord:
    trace_id: str
    timestamp: str
    action: str
    allowed: bool
    reason: str
    payload: dict[str, Any]

    @classmethod
    def create(cls, action: str, allowed: bool, reason: str, payload: dict[str, Any]) -> "AuditRecord":
        return cls(
            trace_id=str(uuid.uuid4()),
            timestamp=datetime.now(timezone.utc).isoformat(),
            action=action,
            allowed=allowed,
            reason=reason,
            payload=payload,
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
