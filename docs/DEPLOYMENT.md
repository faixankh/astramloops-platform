# Deployment

## Local

```bash
uvicorn backend.app.main:app --reload --port 8000
```

## Docker Compose

```bash
docker compose up --build
```

## Kubernetes

```bash
kubectl apply -f infra/k8s/deployment.yaml
```
