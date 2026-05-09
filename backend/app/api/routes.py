from fastapi import APIRouter, Depends
from backend.app.core.security import require_api_key
from backend.app.schemas import (
    PredictionRequest, PredictionResponse, BatchRequest, DriftRequest, CanaryRequest, RetrainingDecision,
    LifecycleRunRequest, LifecycleRunResponse, PromotionGateRequest, ShadowEvaluationRequest,
    FeatureLookupRequest, AlertAcknowledgeRequest,
)
from backend.app.ml.inference import predict_one
from backend.app.ml.validation import validate_dataset
from backend.app.ml.drift import run_drift_report
from backend.app.services.batch import run_batch
from backend.app.services.canary import simulate_canary
from backend.app.services.registry import list_experiments, compare_experiments, list_models, list_predictions, list_drift_reports, list_deployments
from backend.app.services.retraining import decide_retraining
from backend.app.orchestration.lifecycle import run_lifecycle
from backend.app.governance.promotion_gate import evaluate_promotion_gate
from backend.app.governance.audit import read_audit, write_audit
from backend.app.stores.feature_store import lookup_features
from backend.app.services.shadow import run_shadow_evaluation
from backend.app.services.lineage import get_model_lineage
from backend.app.observability.slo import get_slo_status, list_alerts, acknowledge_alert

router = APIRouter(prefix="/api/v1", dependencies=[Depends(require_api_key)])

@router.get("/experiments")
def experiments():
    return {"experiments": list_experiments()}

@router.get("/experiments/compare")
def experiments_compare():
    return compare_experiments()

@router.get("/models")
def models():
    return {"models": list_models()}

@router.post("/predict", response_model=PredictionResponse)
def predict(payload: PredictionRequest):
    return predict_one(payload.model_dump(), route="realtime")

@router.post("/batch-inference")
def batch_inference(payload: BatchRequest):
    return run_batch(payload.input_path, payload.output_path)

@router.post("/validate-data")
def validate_data(path: str = "data/processed/training.csv"):
    return validate_dataset(path)

@router.post("/drift")
def drift(payload: DriftRequest):
    return run_drift_report(payload.reference_path, payload.current_path)

@router.get("/drift")
def drift_reports():
    return {"reports": list_drift_reports()}

@router.get("/predictions")
def predictions(limit: int = 50):
    return {"predictions": list_predictions(limit)}

@router.post("/canary")
def canary(payload: CanaryRequest):
    return simulate_canary(payload.stable_version, payload.candidate_version, payload.traffic_candidate_pct, payload.sample_size)

@router.get("/deployments")
def deployments():
    return {"deployments": list_deployments()}

@router.get("/retraining-decision", response_model=RetrainingDecision)
def retraining_decision():
    return decide_retraining()

@router.post("/lifecycle/run", response_model=LifecycleRunResponse)
def lifecycle_run(payload: LifecycleRunRequest):
    return run_lifecycle(payload.dataset_path, payload.candidate_model, payload.deployment_strategy, payload.require_approval)

@router.post("/governance/promotion-gate")
def promotion_gate(payload: PromotionGateRequest):
    return evaluate_promotion_gate(
        candidate_version=payload.candidate_version,
        baseline_version=payload.baseline_version,
        min_auc_delta=payload.min_auc_delta,
        max_latency_regression_pct=payload.max_latency_regression_pct,
        max_drift_score=payload.max_drift_score,
    )

@router.post("/shadow-evaluation")
def shadow_evaluation(payload: ShadowEvaluationRequest):
    return run_shadow_evaluation(payload.stable_version, payload.shadow_version, payload.sample_size)

@router.post("/feature-store/lookup")
def feature_lookup(payload: FeatureLookupRequest):
    return lookup_features(payload.entity_ids, payload.feature_view)

@router.get("/lineage/model")
def model_lineage():
    return get_model_lineage()

@router.get("/observability/slo")
def slo_status():
    return get_slo_status()

@router.get("/observability/alerts")
def alerts():
    return {"alerts": list_alerts()}

@router.post("/observability/alerts/acknowledge")
def acknowledge(payload: AlertAcknowledgeRequest):
    write_audit("alert_acknowledged", actor=payload.actor, metadata={"alert_id": payload.alert_id, "note": payload.note})
    return acknowledge_alert(payload.alert_id, payload.actor, payload.note)

@router.get("/audit")
def audit(limit: int = 100):
    return {"audit": read_audit(limit)}

@router.get("/system/topology")
def topology():
    return {
        "services": [
            {"name": "FastAPI lifecycle API", "status": "healthy"},
            {"name": "Experiment tracker", "status": "healthy"},
            {"name": "Local model registry", "status": "healthy"},
            {"name": "Feature store adapter", "status": "healthy"},
            {"name": "Drift monitor", "status": "warning"},
            {"name": "Canary controller", "status": "healthy"},
        ],
        "release_state": "candidate_under_canary_review",
        "active_model": "v3",
        "candidate_model": "v4",
    }

@router.get("/evidence")
def evidence_index():
    return {
        "charts": [
            "results/charts/01_experiment_comparison.png",
            "results/charts/03_drift_scorecard.png",
            "results/charts/05_canary_rollout_simulation.png",
            "results/charts/10_slo_burn_rate.png",
            "results/charts/12_model_lineage_dag.png",
        ],
        "infographics": [
            "results/infographics/01_ml_lifecycle_architecture.png",
            "results/infographics/02_monitoring_and_drift_flow.png",
            "results/infographics/04_feature_store_and_lineage.png",
            "results/infographics/06_release_governance_matrix.png",
        ],
        "screenshots": [
            "results/screenshots/01_dashboard_overview.png",
            "results/screenshots/07_feature_store_console.png",
            "results/screenshots/08_lifecycle_orchestration.png",
            "results/screenshots/09_governance_center.png",
        ],
        "reports": [
            "results/reports/evidence_report.md",
            "results/reports/reproducibility_report.md",
            "results/reports/production_readiness_report.md",
        ],
    }
