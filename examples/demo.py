from agent_audit_gate.gate import execute_guarded


def send_refund(payload: dict) -> str:
    return f"Refund sent: {payload['amount']} TL"


if __name__ == "__main__":
    ok1, res1, rec1 = execute_guarded(
        action="refund",
        payload={"amount": 500},
        handler=send_refund,
        max_amount=1000,
    )
    print("Call 1:", ok1, res1, rec1.reason)

    ok2, res2, rec2 = execute_guarded(
        action="refund",
        payload={"amount": 2500},
        handler=send_refund,
        max_amount=1000,
    )
    print("Call 2:", ok2, res2, rec2.reason)
