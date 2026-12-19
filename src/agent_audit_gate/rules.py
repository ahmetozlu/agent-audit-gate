from typing import Any


def check_max_amount(payload: dict[str, Any], max_amount: float) -> tuple[bool, str]:
    amount = payload.get("amount")
    if amount is None:
        return False, "missing_amount"
    if not isinstance(amount, (int, float)) or isinstance(amount, bool):
        return False, "invalid_amount_type"
    if amount > max_amount:
        return False, f"amount_exceeds_limit:{amount}>{max_amount}"
    return True, "ok"
