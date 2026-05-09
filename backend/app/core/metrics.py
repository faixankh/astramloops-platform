from prometheus_client import Counter, Histogram, Gauge, generate_latest, CONTENT_TYPE_LATEST
from starlette.responses import Response

REQUEST_COUNT = Counter("astramloops_requests_total", "Total API requests", ["endpoint", "method"])
PREDICTION_COUNT = Counter("astramloops_predictions_total", "Total model predictions", ["model_version", "route"])
PREDICTION_LATENCY = Histogram("astramloops_prediction_latency_seconds", "Prediction latency", ["model_version"])
DRIFT_SCORE = Gauge("astramloops_drift_score", "Latest aggregate drift score")
ACTIVE_MODEL_VERSION = Gauge("astramloops_active_model_version", "Numeric active model version")


def metrics_response() -> Response:
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
