# Architecture

AstraMLOps is organized around the production ML lifecycle: ingest, validate, train, register, deploy, monitor, detect drift, and retrain. The backend exposes the lifecycle through FastAPI endpoints while the pipelines allow offline reproducibility.

## Backend modules

- `core`: configuration, security, and Prometheus metrics
- `db`: SQLite adapter for portable local persistence
- `ml`: feature coercion, training, inference, validation, and drift
- `services`: registry access, batch inference, canary simulation, retraining decision
- `api`: HTTP route layer

## Production extension points

- SQLite can be replaced with PostgreSQL
- Local artifact storage can be replaced with S3/MinIO/GCS
- Local registry metadata can be connected to MLflow Tracking Server
- Prometheus endpoint can be scraped by Grafana Cloud or self-hosted Prometheus
- Docker Compose can be promoted to Kubernetes deployment
