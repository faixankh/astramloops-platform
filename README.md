# AstraMLOps: Production AI Deployment, Monitoring, and Model Lifecycle Platform

AstraMLOps is an end-to-end production machine learning platform that takes a model from data ingestion to governed deployment and monitoring. It is built as a full-stack engineering system, not a notebook demonstration.

The repository demonstrates dataset ingestion, data validation, feature store lookup, training, experiment tracking, model registry, real-time inference, batch inference, prediction logging, drift detection, SLO monitoring, shadow evaluation, canary deployment, promotion gates, audit logging, retraining triggers, Docker deployment, CI/CD and a reproducible evidence package.

## Visual proof

![Dashboard](results/screenshots/01_dashboard_overview.png)

| Architecture | Lifecycle orchestration |
|---|---|
| ![Architecture](results/infographics/01_ml_lifecycle_architecture.png) | ![Lifecycle](results/screenshots/08_lifecycle_orchestration.png) |

| Experiments | Drift and retraining |
|---|---|
| ![Experiments](results/charts/01_experiment_comparison.png) | ![Drift](results/charts/08_retraining_trigger.png) |

## Core capabilities

- Dataset ingestion with schema validation and data quality reports
- Data contracts under `configs/data_contract.yaml`
- Feature store adapter with online/offline serving contract
- Reproducible training pipeline and experiment comparison
- Versioned local model registry with model cards
- Real-time inference API protected by API key authentication
- Batch inference pipeline with exported prediction files
- Structured prediction logging and audit records
- Drift detection using feature-level PSI-style reports
- SLO monitoring for availability, latency, error rate, and error budget burn
- Shadow deployment evaluation with cohort disagreement analysis
- Canary deployment simulation with rollback guardrails
- Promotion gate for quality, drift, latency, data validation and governance checks
- Automated retraining decision logic
- FastAPI backend, Next.js dashboard, Docker, Docker Compose, Kubernetes and Terraform starters
- GitHub Actions CI and test suite
- Evidence package containing charts, screenshots, infographics, reports, tables and JSON logs

## Repository structure

```text
backend/              FastAPI platform API, services, governance and observability modules
frontend/             Next.js dashboard with lifecycle, registry, monitoring, drift and evidence pages
pipelines/            Training, validation, batch inference, drift, canary and retraining scripts
configs/              Data contracts, monitoring, security, training and governance policy
models/registry/      Versioned model artifacts and registry metadata
monitoring/           Prometheus and Grafana starter configuration
infra/                Docker, Kubernetes and Terraform deployment assets
results/              Evidence package: charts, screenshots, infographics, reports, logs, tables
scripts/              Seed and evidence generation utilities
tests/                Backend and lifecycle tests
```

## Quick start

```bash
cd AstraMLOps_Production_AI_Lifecycle_Platform
python -m venv .venv
source .venv/Scripts/activate   # Windows Git Bash
pip install -r backend/requirements.txt
python scripts/seed_platform.py
python scripts/generate_advanced_evidence_assets.py
uvicorn backend.app.main:app --reload --host 127.0.0.1 --port 8000
```

Open:

```text
http://127.0.0.1:8000/docs
http://127.0.0.1:8000/health
http://127.0.0.1:8000/metrics
```

The local API key is:

```text
x-api-key: demo-mlops-key
```

## Frontend

```bash
cd frontend
npm install
npm run dev
```

Open:

```text
http://127.0.0.1:3000/dashboard
http://127.0.0.1:3000/lifecycle
http://127.0.0.1:3000/evidence
```

## Reproduce evidence

```bash
python scripts/seed_platform.py
python pipelines/train_model.py
python pipelines/batch_inference.py
python pipelines/run_drift_report.py
python pipelines/canary_simulation.py
python pipelines/retraining_trigger.py
python scripts/generate_advanced_evidence_assets.py
pytest -q
```

## API examples

```bash
curl http://127.0.0.1:8000/health
```

```bash
curl -X POST http://127.0.0.1:8000/api/v1/predict \
  -H "Content-Type: application/json" \
  -H "x-api-key: demo-mlops-key" \
  -d '{"customer_tenure": 18, "monthly_spend": 72.4, "support_tickets": 3, "contract_type": "annual", "region": "EU"}'
```

```bash
curl -X POST http://127.0.0.1:8000/api/v1/lifecycle/run \
  -H "Content-Type: application/json" \
  -H "x-api-key: demo-mlops-key" \
  -d '{"dataset_path":"data/processed/training.csv","candidate_model":"gradient_boosting_v4","deployment_strategy":"canary","require_approval":true}'
```

```bash
curl -X POST http://127.0.0.1:8000/api/v1/governance/promotion-gate \
  -H "Content-Type: application/json" \
  -H "x-api-key: demo-mlops-key" \
  -d '{"candidate_version":"v4","baseline_version":"v3"}'
```

## Evidence index

Important files for GitHub reviewers:

```text
results/screenshots/01_dashboard_overview.png
results/screenshots/08_lifecycle_orchestration.png
results/screenshots/09_governance_center.png
results/infographics/01_ml_lifecycle_architecture.png
results/infographics/04_feature_store_and_lineage.png
results/infographics/06_release_governance_matrix.png
results/charts/01_experiment_comparison.png
results/charts/03_drift_scorecard.png
results/charts/10_slo_burn_rate.png
results/charts/12_model_lineage_dag.png
results/reports/evidence_report.md
results/reports/production_readiness_report.md
```

## Docker

```bash
docker compose up --build
```

Services:

```text
Backend API: http://localhost:8000
Frontend:    http://localhost:3000
Prometheus:  http://localhost:9090
```

## Design note

The default implementation is local-first so it runs on a laptop without paid cloud credentials. The architecture is deliberately adapter-based so PostgreSQL, S3-compatible storage, an MLflow tracking server, managed feature stores, Prometheus/Grafana and Kubernetes can be attached without rewriting the lifecycle modules.
