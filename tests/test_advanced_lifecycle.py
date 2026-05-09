from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)
HEADERS = {"x-api-key": "demo-mlops-key"}

def test_lifecycle_run_returns_governed_stages():
    res = client.post("/api/v1/lifecycle/run", headers=HEADERS, json={"dataset_path":"data/processed/training.csv", "candidate_model":"gradient_boosting_v4", "deployment_strategy":"canary", "require_approval":True})
    assert res.status_code == 200
    payload = res.json()
    assert payload["status"] == "completed_with_release_controls"
    assert len(payload["stages"]) >= 8
    assert "promotion_decision" in payload

def test_promotion_gate_and_lineage_available():
    gate = client.post("/api/v1/governance/promotion-gate", headers=HEADERS, json={"candidate_version":"v4","baseline_version":"v3"})
    assert gate.status_code == 200
    assert gate.json()["decision"] in {"approved_for_canary", "blocked_pending_remediation"}
    lineage = client.get("/api/v1/lineage/model", headers=HEADERS)
    assert lineage.status_code == 200
    assert len(lineage.json()["nodes"]) >= 5

def test_feature_store_and_slo_available():
    features = client.post("/api/v1/feature-store/lookup", headers=HEADERS, json={"entity_ids":["cust_1","cust_2"],"feature_view":"customer_churn_features:v1"})
    assert features.status_code == 200
    assert len(features.json()["records"]) == 2
    slo = client.get("/api/v1/observability/slo", headers=HEADERS)
    assert slo.status_code == 200
    assert slo.json()["status"] == "within_budget"
