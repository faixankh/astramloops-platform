from __future__ import annotations
import json, uuid
from datetime import datetime
from pathlib import Path
import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from backend.app.ml.features import NUMERIC_FEATURES, CATEGORICAL_FEATURES, coerce_frame
from backend.app.db.sqlite import upsert


def _pipeline(kind: str):
    pre = ColumnTransformer([
        ("num", StandardScaler(), NUMERIC_FEATURES),
        ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_FEATURES),
    ])
    if kind == "logistic_regression":
        clf = LogisticRegression(max_iter=500)
    elif kind == "random_forest":
        clf = RandomForestClassifier(n_estimators=60, max_depth=7, random_state=42, class_weight="balanced", n_jobs=-1)
    else:
        clf = GradientBoostingClassifier(n_estimators=80, learning_rate=0.06, max_depth=3, random_state=42)
    return Pipeline([("features", pre), ("model", clf)])


def train_and_register(dataset_path: str, model_kind: str, version: str, registry_dir: str = "models/registry") -> dict:
    df = pd.read_csv(dataset_path)
    X = coerce_frame(df)
    y = df["label_churn"].astype(int)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
    pipe = _pipeline(model_kind)
    pipe.fit(X_train, y_train)
    prob = pipe.predict_proba(X_test)[:, 1]
    pred = (prob >= 0.42).astype(int)
    metrics = {
        "accuracy": round(float(accuracy_score(y_test, pred)), 4),
        "precision": round(float(precision_score(y_test, pred, zero_division=0)), 4),
        "recall": round(float(recall_score(y_test, pred, zero_division=0)), 4),
        "f1": round(float(f1_score(y_test, pred, zero_division=0)), 4),
        "roc_auc": round(float(roc_auc_score(y_test, prob)), 4),
    }
    run_id = f"run_{uuid.uuid4().hex[:12]}"
    registry = Path(registry_dir)
    registry.mkdir(parents=True, exist_ok=True)
    artifact_path = registry / f"churn_model_{version}.joblib"
    joblib.dump({"pipeline": pipe, "version": version, "features": list(X.columns), "metrics": metrics}, artifact_path)
    started_at = datetime.utcnow().isoformat()
    params = {"model_kind": model_kind, "train_rows": len(X_train), "test_rows": len(X_test), "threshold": 0.42}
    upsert("experiments", {
        "run_id": run_id,
        "model_name": "customer_churn_risk",
        "model_version": version,
        "started_at": started_at,
        "metrics_json": json.dumps(metrics),
        "params_json": json.dumps(params),
        "artifact_path": str(artifact_path),
        "status": "completed",
    }, "run_id")
    stage = "Production" if version == "v3" else "Candidate"
    upsert("model_registry", {
        "model_version": version,
        "model_name": "customer_churn_risk",
        "stage": stage,
        "metric_auc": metrics["roc_auc"],
        "metric_f1": metrics["f1"],
        "artifact_path": str(artifact_path),
        "created_at": started_at,
        "model_card_path": f"results/model_cards/model_card_{version}.md",
    }, "model_version")
    return {"run_id": run_id, "version": version, "metrics": metrics, "artifact_path": str(artifact_path), "params": params}
