from pydantic import BaseModel, Field
from typing import Any, Literal

class HealthResponse(BaseModel):
    status: str
    service: str
    version: str

class PredictionRequest(BaseModel):
    customer_tenure: float = Field(..., ge=0, le=120)
    monthly_spend: float = Field(..., ge=0, le=1000)
    support_tickets: int = Field(..., ge=0, le=50)
    contract_type: str
    region: str

class PredictionResponse(BaseModel):
    prediction_id: str
    model_version: str
    prediction: int
    churn_probability: float
    risk_band: str
    latency_ms: float
    explanation: dict[str, Any]

class BatchRequest(BaseModel):
    input_path: str = "data/processed/current_scoring.csv"
    output_path: str = "storage/artifacts/batch_predictions.csv"

class DriftRequest(BaseModel):
    reference_path: str = "data/processed/reference.csv"
    current_path: str = "data/processed/current.csv"

class CanaryRequest(BaseModel):
    stable_version: str = "v2"
    candidate_version: str = "v3"
    traffic_candidate_pct: float = Field(10, ge=0, le=100)
    sample_size: int = Field(500, ge=10, le=10000)

class RetrainingDecision(BaseModel):
    should_retrain: bool
    reasons: list[str]
    thresholds: dict[str, float]
    latest_metrics: dict[str, float]

class LifecycleRunRequest(BaseModel):
    dataset_path: str = "data/processed/training.csv"
    candidate_model: str = "gradient_boosting_v4"
    deployment_strategy: Literal["shadow", "canary", "blue_green"] = "canary"
    require_approval: bool = True

class LifecycleRunResponse(BaseModel):
    run_id: str
    status: str
    stages: list[dict[str, Any]]
    promotion_decision: dict[str, Any]
    evidence: list[str]

class PromotionGateRequest(BaseModel):
    candidate_version: str = "v4"
    baseline_version: str = "v3"
    min_auc_delta: float = 0.003
    max_latency_regression_pct: float = 8.0
    max_drift_score: float = 0.18
    require_model_card: bool = True

class ShadowEvaluationRequest(BaseModel):
    stable_version: str = "v3"
    shadow_version: str = "v4"
    sample_size: int = Field(1000, ge=100, le=50000)

class FeatureLookupRequest(BaseModel):
    entity_ids: list[str] = Field(default_factory=lambda: ["cust_0001", "cust_0042", "cust_0201"])
    feature_view: str = "customer_churn_features:v1"

class AlertAcknowledgeRequest(BaseModel):
    alert_id: str
    actor: str = "platform-owner"
    note: str = "Acknowledged during review."
