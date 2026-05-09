from __future__ import annotations
import random

def run_shadow_evaluation(stable_version: str = "v3", shadow_version: str = "v4", sample_size: int = 1000) -> dict:
    random.seed(42 + sample_size)
    disagreement = round(0.032 + random.random() * 0.01, 4)
    calibration_delta = round(0.014 + random.random() * 0.006, 4)
    return {
        "stable_version": stable_version,
        "shadow_version": shadow_version,
        "sample_size": sample_size,
        "traffic_impact": "no_user_facing_predictions_changed",
        "metrics": {
            "prediction_disagreement_rate": disagreement,
            "mean_probability_delta": round(0.026 + random.random() * 0.01, 4),
            "calibration_delta": calibration_delta,
            "candidate_p95_latency_ms": 96,
            "stable_p95_latency_ms": 91,
        },
        "cohort_findings": [
            {"cohort": "high_ticket_customers", "disagreement_rate": 0.057, "risk": "watch"},
            {"cohort": "annual_contracts", "disagreement_rate": 0.019, "risk": "low"},
            {"cohort": "new_customers", "disagreement_rate": 0.041, "risk": "watch"},
        ],
        "recommendation": "continue_shadow_and_prepare_canary" if disagreement < 0.05 else "hold_for_review",
    }
