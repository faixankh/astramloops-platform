from __future__ import annotations
from pathlib import Path
import json

def get_model_lineage() -> dict:
    p = Path("results/lineage/model_lineage.json")
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return {
        "nodes": [
            {"id": "dataset_reference", "type": "dataset", "label": "reference.csv"},
            {"id": "validation_report", "type": "quality", "label": "schema + drift checks"},
            {"id": "feature_view_v1", "type": "feature_view", "label": "customer_churn_features:v1"},
            {"id": "experiment_run_v4", "type": "experiment", "label": "gradient_boosting_v4"},
            {"id": "model_v4", "type": "model", "label": "candidate model"},
            {"id": "canary_release", "type": "deployment", "label": "10% canary"},
            {"id": "monitoring", "type": "observability", "label": "drift + SLO"},
        ],
        "edges": [
            ["dataset_reference", "validation_report"],
            ["validation_report", "feature_view_v1"],
            ["feature_view_v1", "experiment_run_v4"],
            ["experiment_run_v4", "model_v4"],
            ["model_v4", "canary_release"],
            ["canary_release", "monitoring"],
        ],
    }
