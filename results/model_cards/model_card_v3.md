# Model Card: Churn Model V3

## Intended use
Customer churn risk scoring for retention prioritization, dashboard monitoring, and batch analysis.

## Lifecycle status

- Version: `v3`
- Stage: `production`
- ROC-AUC: `0.924`
- Serving mode: realtime + batch
- Governance status: model card present; release policy attached

## Training data
Synthetic reproducible customer lifecycle dataset with tenure, monthly spend, support tickets, contract type, region, and churn target.

## Performance evidence
See `results/tables/experiment_comparison.csv`, `results/charts/01_experiment_comparison.png`, and `results/reports/evidence_report.md`.

## Monitoring requirements
The model must be monitored for prediction latency, input feature drift, calibration drift, error budget burn, and cohort-level prediction disagreement during candidate releases.
