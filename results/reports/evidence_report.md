# AstraMLOps Evidence Report

This report summarizes the reproducible evidence included with the repository.

## Model lifecycle evidence

- `results/benchmarks/training_runs.json` records comparable experiments from v1 to v4.
- `models/registry/registry.json` records lifecycle state for archived, staging, production, and candidate versions.
- `results/model_cards/` contains model cards for production and candidate models.
- `results/lineage/model_lineage.json` traces data source to monitored deployment.

## Deployment evidence

- `results/deployments/deployments.json` contains production, canary, and shadow deployment states.
- `results/charts/05_canary_rollout_simulation.png` visualizes the traffic ramp and rollback threshold.
- `results/charts/13_shadow_evaluation.png` shows cohort-level disagreement during shadow testing.

## Monitoring evidence

- `results/observability/slo_status.json` records availability, p95/p99 latency, error rate, and error budget burn.
- `results/logs/prediction_log.jsonl` contains structured prediction logs.
- `results/observability/alerts.json` records warning/info alerts and ownership.

## Data quality and drift evidence

- `configs/data_contract.yaml` defines schema and quality policy.
- `results/data_quality/latest_validation_report.json` records validation checks.
- `results/drift/latest_drift_report.json` records feature-level drift scores.
- `results/charts/03_drift_scorecard.png` and `results/charts/08_retraining_trigger.png` show drift status and retraining signal.

## Visual evidence

The strongest assets for GitHub presentation are:

- `results/screenshots/01_dashboard_overview.png`
- `results/screenshots/08_lifecycle_orchestration.png`
- `results/screenshots/09_governance_center.png`
- `results/infographics/01_ml_lifecycle_architecture.png`
- `results/infographics/04_feature_store_and_lineage.png`
- `results/infographics/06_release_governance_matrix.png`
- `results/charts/01_experiment_comparison.png`
- `results/charts/10_slo_burn_rate.png`
- `results/charts/12_model_lineage_dag.png`
