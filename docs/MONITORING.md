# Monitoring

The platform emits Prometheus-style metrics from `/metrics`:

- `astramloops_requests_total`
- `astramloops_predictions_total`
- `astramloops_prediction_latency_seconds`
- `astramloops_drift_score`
- `astramloops_active_model_version`

Prediction events are also persisted to SQLite and JSONL under `results/logs/prediction_log.jsonl`.
