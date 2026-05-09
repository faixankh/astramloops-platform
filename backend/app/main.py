from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from backend.app.api.routes import router
from backend.app.core.config import settings
from backend.app.core.metrics import REQUEST_COUNT, metrics_response
from backend.app.schemas import HealthResponse
from backend.app.db.sqlite import connect

app = FastAPI(
    title="AstraMLOps API",
    version=settings.version,
    description="Production AI lifecycle API for training, registry, deployment, inference, monitoring, drift, and retraining decisions.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.middleware("http")
async def record_metrics(request: Request, call_next):
    response = await call_next(request)
    REQUEST_COUNT.labels(endpoint=request.url.path, method=request.method).inc()
    return response

@app.on_event("startup")
def startup() -> None:
    connect().close()

@app.get("/health", response_model=HealthResponse)
def health():
    return {"status": "healthy", "service": settings.app_name, "version": settings.version}

@app.get("/metrics")
def metrics():
    return metrics_response()

app.include_router(router)
