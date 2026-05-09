# Security Notes

- API key authentication is enabled for all lifecycle endpoints.
- Prediction events are logged with model version and request route for auditability.
- Deployment promotion is governed by metrics, drift, and canary thresholds.
- Secrets should be injected through environment variables or Kubernetes secrets in production.
