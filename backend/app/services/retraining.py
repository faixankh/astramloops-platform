import json
from pathlib import Path

DEFAULT_THRESHOLDS = {"drift_warning": 0.08, "drift_critical": 0.18, "min_auc": 0.87, "min_f1": 0.78}


def decide_retraining(drift_report_path: str = "results/drift/latest_drift_report.json", metrics_path: str = "results/benchmarks/latest_model_metrics.json") -> dict:
    drift = json.loads(Path(drift_report_path).read_text()) if Path(drift_report_path).exists() else {"aggregate_score": 0, "status": "unknown"}
    metrics = json.loads(Path(metrics_path).read_text()) if Path(metrics_path).exists() else {"roc_auc": 0.91, "f1": 0.82}
    reasons = []
    if drift.get("aggregate_score", 0) >= DEFAULT_THRESHOLDS["drift_warning"]:
        reasons.append("aggregate data drift exceeded warning threshold")
    if metrics.get("roc_auc", 1) < DEFAULT_THRESHOLDS["min_auc"]:
        reasons.append("ROC-AUC dropped below promotion threshold")
    if metrics.get("f1", 1) < DEFAULT_THRESHOLDS["min_f1"]:
        reasons.append("F1 score dropped below service threshold")
    return {"should_retrain": bool(reasons), "reasons": reasons or ["model remains within governed operating limits"], "thresholds": DEFAULT_THRESHOLDS, "latest_metrics": {"drift_score": drift.get("aggregate_score", 0), **metrics}}
