from __future__ import annotations
import json, time, uuid
from datetime import datetime
from pathlib import Path
import joblib
import pandas as pd
from backend.app.core.config import settings
from backend.app.db.sqlite import upsert
from backend.app.ml.features import coerce_frame
from backend.app.core.metrics import PREDICTION_COUNT, PREDICTION_LATENCY


def load_model(path: str | None = None) -> dict:
    p = Path(path) if path else settings.active_model
    if not p.exists():
        fallback = Path("models/registry/churn_model_v3.joblib")
        p = fallback if fallback.exists() else p
    return joblib.load(p)


def risk_band(prob: float) -> str:
    if prob >= 0.75:
        return "critical"
    if prob >= 0.55:
        return "elevated"
    if prob >= 0.35:
        return "watch"
    return "low"


def predict_one(features: dict, route: str = "realtime") -> dict:
    started = time.perf_counter()
    model_bundle = load_model()
    df = coerce_frame(pd.DataFrame([features]))
    prob = float(model_bundle["pipeline"].predict_proba(df)[:, 1][0])
    pred = int(prob >= 0.5)
    latency_ms = (time.perf_counter() - started) * 1000
    version = model_bundle.get("version", "v3")
    prediction_id = f"pred_{uuid.uuid4().hex[:12]}"
    explanation = {
        "top_factors": [
            {"feature": "support_tickets", "direction": "higher risk when elevated"},
            {"feature": "contract_type", "direction": "annual and enterprise contracts reduce risk"},
            {"feature": "monthly_spend", "direction": "extreme spend changes can increase risk"},
        ],
        "model_family": model_bundle["pipeline"].named_steps["model"].__class__.__name__,
    }
    record = {
        "prediction_id": prediction_id,
        "model_version": version,
        "created_at": datetime.utcnow().isoformat(),
        "route": route,
        "features_json": json.dumps(features),
        "prediction": pred,
        "probability": prob,
        "latency_ms": latency_ms,
    }
    upsert("predictions", record, "prediction_id")
    settings.log_path.parent.mkdir(parents=True, exist_ok=True)
    with settings.log_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")
    PREDICTION_COUNT.labels(model_version=version, route=route).inc()
    PREDICTION_LATENCY.labels(model_version=version).observe(latency_ms / 1000)
    return {
        "prediction_id": prediction_id,
        "model_version": version,
        "prediction": pred,
        "churn_probability": round(prob, 5),
        "risk_band": risk_band(prob),
        "latency_ms": round(latency_ms, 3),
        "explanation": explanation,
    }
