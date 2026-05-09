from __future__ import annotations
from pathlib import Path
import json, time, uuid

AUDIT_PATH = Path("results/logs/audit_log.jsonl")

def write_audit(action: str, actor: str = "system", metadata: dict | None = None) -> dict:
    AUDIT_PATH.parent.mkdir(parents=True, exist_ok=True)
    record = {
        "audit_id": f"audit_{uuid.uuid4().hex[:12]}",
        "ts": round(time.time(), 3),
        "actor": actor,
        "action": action,
        "metadata": metadata or {},
    }
    with AUDIT_PATH.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")
    return record

def read_audit(limit: int = 100) -> list[dict]:
    if not AUDIT_PATH.exists():
        return []
    rows = [json.loads(line) for line in AUDIT_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]
    return rows[-limit:][::-1]
