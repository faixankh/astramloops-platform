# Advanced API Surface

All protected endpoints require:

```text
x-api-key: demo-mlops-key
```

## Lifecycle orchestration

```bash
curl -X POST http://127.0.0.1:8000/api/v1/lifecycle/run \
  -H "Content-Type: application/json" \
  -H "x-api-key: demo-mlops-key" \
  -d '{"dataset_path":"data/processed/training.csv","candidate_model":"gradient_boosting_v4","deployment_strategy":"canary","require_approval":true}'
```

## Promotion gate

```bash
curl -X POST http://127.0.0.1:8000/api/v1/governance/promotion-gate \
  -H "Content-Type: application/json" \
  -H "x-api-key: demo-mlops-key" \
  -d '{"candidate_version":"v4","baseline_version":"v3"}'
```

## Shadow evaluation

```bash
curl -X POST http://127.0.0.1:8000/api/v1/shadow-evaluation \
  -H "Content-Type: application/json" \
  -H "x-api-key: demo-mlops-key" \
  -d '{"stable_version":"v3","shadow_version":"v4","sample_size":1200}'
```

## Feature store lookup

```bash
curl -X POST http://127.0.0.1:8000/api/v1/feature-store/lookup \
  -H "Content-Type: application/json" \
  -H "x-api-key: demo-mlops-key" \
  -d '{"entity_ids":["cust_0001","cust_0042"],"feature_view":"customer_churn_features:v1"}'
```

## Observability

```bash
curl http://127.0.0.1:8000/api/v1/observability/slo -H "x-api-key: demo-mlops-key"
curl http://127.0.0.1:8000/api/v1/observability/alerts -H "x-api-key: demo-mlops-key"
curl http://127.0.0.1:8000/api/v1/lineage/model -H "x-api-key: demo-mlops-key"
```
