import json
from pathlib import Path
from typing import Any, Callable
from .models import AuditRecord
from .rules import check_max_amount


def execute_guarded(
    action: str,
    payload: dict[str, Any],
    handler: Callable[[dict[str, Any]], Any],
    max_amount: float,
    audit_log_path: str = "audit.jsonl",
) -> tuple[bool, Any, AuditRecord]:
    allowed, reason = check_max_amount(payload, max_amount=max_amount)
    record = AuditRecord.create(action=action, allowed=allowed, reason=reason, payload=payload)

    log_file = Path(audit_log_path)
    with log_file.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record.to_dict(), ensure_ascii=False) + "\n")

    if not allowed:
        return False, None, record

    result = handler(payload)
    return True, result, record
