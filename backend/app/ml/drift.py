from __future__ import annotations
import json, uuid, math
from datetime import datetime
from pathlib import Path
import numpy as np
import pandas as pd
from backend.app.db.sqlite import upsert
from backend.app.core.metrics import DRIFT_SCORE


def population_stability_index(ref: pd.Series, cur: pd.Series, bins: int = 10) -> float:
    ref = pd.to_numeric(ref, errors="coerce").dropna()
    cur = pd.to_numeric(cur, errors="coerce").dropna()
    if len(ref) == 0 or len(cur) == 0:
        return 0.0
    cuts = np.quantile(ref, np.linspace(0, 1, bins + 1))
    cuts = np.unique(cuts)
    if len(cuts) <= 2:
        cuts = np.linspace(ref.min(), ref.max() + 1e-6, bins + 1)
    ref_counts = np.histogram(ref, bins=cuts)[0] / max(len(ref), 1)
    cur_counts = np.histogram(cur, bins=cuts)[0] / max(len(cur), 1)
    ref_counts = np.where(ref_counts == 0, 1e-6, ref_counts)
    cur_counts = np.where(cur_counts == 0, 1e-6, cur_counts)
    return float(np.sum((cur_counts - ref_counts) * np.log(cur_counts / ref_counts)))


def categorical_shift(ref: pd.Series, cur: pd.Series) -> float:
    keys = sorted(set(ref.dropna().unique()).union(set(cur.dropna().unique())))
    total = 0.0
    for k in keys:
        a = (ref == k).mean()
        b = (cur == k).mean()
        total += abs(float(a - b))
    return total / 2


def run_drift_report(reference_path: str, current_path: str, output_path: str = "results/drift/latest_drift_report.json") -> dict:
    ref = pd.read_csv(reference_path)
    cur = pd.read_csv(current_path)
    numeric = ["customer_tenure", "monthly_spend", "support_tickets"]
    categorical = ["contract_type", "region"]
    features = {}
    for col in numeric:
        features[col] = {"method": "psi", "score": round(population_stability_index(ref[col], cur[col]), 5)}
    for col in categorical:
        features[col] = {"method": "total_variation_distance", "score": round(categorical_shift(ref[col], cur[col]), 5)}
    aggregate = float(np.mean([v["score"] for v in features.values()]))
    status = "critical" if aggregate > 0.18 else "warning" if aggregate > 0.08 else "healthy"
    report = {
        "report_id": f"drift_{uuid.uuid4().hex[:12]}",
        "created_at": datetime.utcnow().isoformat(),
        "reference_path": reference_path,
        "current_path": current_path,
        "aggregate_score": round(aggregate, 5),
        "status": status,
        "feature_scores": features,
        "recommendations": [
            "Compare recent data contracts against training data assumptions.",
            "Run candidate retraining when aggregate drift remains above the warning threshold.",
            "Segment drift by region and contract type before model promotion.",
        ],
    }
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    Path(output_path).write_text(json.dumps(report, indent=2), encoding="utf-8")
    upsert("drift_reports", {
        "report_id": report["report_id"],
        "created_at": report["created_at"],
        "reference_path": reference_path,
        "current_path": current_path,
        "aggregate_score": report["aggregate_score"],
        "status": status,
        "report_path": output_path,
    }, "report_id")
    DRIFT_SCORE.set(report["aggregate_score"])
    return report
