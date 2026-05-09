from __future__ import annotations
import json, uuid, random
from datetime import datetime
from backend.app.db.sqlite import upsert


def simulate_canary(stable_version: str, candidate_version: str, traffic_candidate_pct: float, sample_size: int) -> dict:
    random.seed(42 + int(traffic_candidate_pct))
    candidate_n = int(sample_size * traffic_candidate_pct / 100)
    stable_n = sample_size - candidate_n
    stable_latency = [max(20, random.gauss(82, 11)) for _ in range(stable_n)] or [82.0]
    candidate_latency = [max(20, random.gauss(76, 9)) for _ in range(candidate_n or 1)]
    stable_errors = sum(1 for _ in range(stable_n) if random.random() < 0.012)
    candidate_errors = sum(1 for _ in range(candidate_n) if random.random() < 0.009)
    metrics = {
        "stable": {"requests": stable_n, "p95_latency_ms": round(sorted(stable_latency)[int(0.95 * max(len(stable_latency)-1,0))], 2), "error_rate": round(stable_errors / max(stable_n, 1), 4)},
        "candidate": {"requests": candidate_n, "p95_latency_ms": round(sorted(candidate_latency)[int(0.95 * max(len(candidate_latency)-1,0))], 2), "error_rate": round(candidate_errors / max(candidate_n, 1), 4)},
    }
    decision = "promote_candidate" if metrics["candidate"]["error_rate"] <= metrics["stable"]["error_rate"] + 0.005 and metrics["candidate"]["p95_latency_ms"] <= metrics["stable"]["p95_latency_ms"] + 15 else "hold_candidate"
    payload = {
        "deployment_id": f"deploy_{uuid.uuid4().hex[:12]}",
        "created_at": datetime.utcnow().isoformat(),
        "stable_version": stable_version,
        "candidate_version": candidate_version,
        "traffic_candidate_pct": traffic_candidate_pct,
        "status": decision,
        "metrics": metrics,
    }
    db_payload = {k: v for k, v in payload.items() if k != "metrics"}
    db_payload["metrics_json"] = json.dumps(metrics)
    upsert("deployments", db_payload, "deployment_id")
    return payload
