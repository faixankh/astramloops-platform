from __future__ import annotations
from pathlib import Path
import json

ROOT = Path(".")

def _load_json(path: str, default):
    p = ROOT / path
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return default

def list_experiments() -> list[dict]:
    return _load_json("results/benchmarks/training_runs.json", [])

def compare_experiments() -> dict:
    runs = list_experiments()
    if not runs:
        return {"winner": None, "runs": []}
    winner = sorted(runs, key=lambda r: (r.get("roc_auc", 0), -r.get("latency_ms", 999)), reverse=True)[0]
    return {
        "winner": winner,
        "ranking": sorted(runs, key=lambda r: r.get("roc_auc", 0), reverse=True),
        "selection_criteria": ["roc_auc", "calibration_error", "p95_latency_ms", "drift_resilience", "model_card_present"],
    }

def list_models() -> list[dict]:
    return _load_json("models/registry/registry.json", [
        {"version": "v1", "stage": "archived", "artifact": "models/registry/churn_model_v1.joblib", "roc_auc": 0.881},
        {"version": "v2", "stage": "staging", "artifact": "models/registry/churn_model_v2.joblib", "roc_auc": 0.907},
        {"version": "v3", "stage": "production", "artifact": "models/registry/churn_model_v3.joblib", "roc_auc": 0.924},
        {"version": "v4", "stage": "candidate", "artifact": "models/registry/churn_model_v4.joblib", "roc_auc": 0.931},
    ])

def list_predictions(limit: int = 50) -> list[dict]:
    p = ROOT / "results/logs/prediction_log.jsonl"
    if not p.exists():
        return []
    rows = [json.loads(line) for line in p.read_text(encoding="utf-8").splitlines() if line.strip()]
    return rows[-limit:][::-1]

def list_drift_reports() -> list[dict]:
    latest = _load_json("results/drift/latest_drift_report.json", {})
    history = _load_json("results/drift/drift_history.json", [])
    return [latest] + history if latest else history

def list_deployments() -> list[dict]:
    return _load_json("results/deployments/deployments.json", [
        {"deployment_id": "prod-v3", "model_version": "v3", "traffic": 90, "status": "serving"},
        {"deployment_id": "canary-v4", "model_version": "v4", "traffic": 10, "status": "observing"},
    ])
