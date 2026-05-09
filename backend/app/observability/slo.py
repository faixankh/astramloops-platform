from __future__ import annotations
from pathlib import Path
import json

DEFAULT_SLO = {
    "availability_target": 0.995,
    "observed_availability": 0.9972,
    "p95_latency_target_ms": 150,
    "p95_latency_ms": 91,
    "p99_latency_ms": 138,
    "error_rate_target": 0.01,
    "error_rate": 0.0028,
    "error_budget_burn": 0.61,
    "status": "within_budget",
}

def get_slo_status() -> dict:
    p = Path("results/observability/slo_status.json")
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return DEFAULT_SLO

def list_alerts() -> list[dict]:
    p = Path("results/observability/alerts.json")
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return [
        {"alert_id": "alert_drift_001", "severity": "warning", "name": "Feature drift elevated", "status": "open", "owner": "ml-platform", "trigger": "PSI monthly_spend > 0.2"},
        {"alert_id": "alert_latency_002", "severity": "info", "name": "Canary p95 below rollback limit", "status": "observing", "owner": "ml-platform", "trigger": "canary p95 < 150ms"},
    ]

def acknowledge_alert(alert_id: str, actor: str, note: str) -> dict:
    alerts = list_alerts()
    for alert in alerts:
        if alert["alert_id"] == alert_id:
            alert["status"] = "acknowledged"
            alert["acknowledged_by"] = actor
            alert["note"] = note
            break
    p = Path("results/observability/alerts.json")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(alerts, indent=2), encoding="utf-8")
    return {"alerts": alerts, "acknowledged": alert_id}
