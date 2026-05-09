# Model Card: Churn Model V4

## Intended use
Customer churn risk scoring for retention prioritization, dashboard monitoring, and batch analysis.

## Lifecycle status

- Version: `v4`
- Stage: `candidate`
- ROC-AUC: `0.931`
- Serving mode: realtime + batch
- Governance status: model card present; release policy attached

## Training data
Synthetic reproducible customer lifecycle dataset with tenure, monthly spend, support tickets, contract type, region, and churn target.

## Performance evidence
See `results/tables/experiment_comparison.csv`, `results/charts/01_experiment_comparison.png`, and `results/reports/evidence_report.md`.

## Monitoring requirements
The model must be monitored for prediction latency, input feature drift, calibration drift, error budget burn, and cohort-level prediction disagreement during candidate releases.
