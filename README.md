# agent-audit-gate

Deterministic guardrail and audit log wrapper for AI agent tool calls.

Instead of asking an LLM to "please stay within limits" via prompts, `agent-audit-gate` sits right before side-effecting handlers, enforces explicit rules (starting with a max-amount check), blocks violations, and records every decision to `audit.jsonl`.

## Why This Exists

- **LLMs propose, gates decide:** Models can still emit bad arguments or exceed thresholds.
- **Zero-dependency core:** Standard-library Python checks that are easy to inspect and test.
- **Auditability by default:** Allowed and blocked calls both get a `trace_id`, timestamp, and reason.

## Current Scope (v0.1)

- Single deterministic rule: `check_max_amount` (`amount <= max_amount`)
- Wrapper entrypoint: `execute_guarded(...)`
- Append-only audit trail: `audit.jsonl`

## Repository Layout

```text
.
├── examples/
│   └── demo.py
└── src/
    └── agent_audit_gate/
        ├── __init__.py
        ├── gate.py
        ├── models.py
        └── rules.py
