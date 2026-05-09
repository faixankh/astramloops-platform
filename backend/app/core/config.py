from pathlib import Path
from pydantic import BaseModel
import os

class Settings(BaseModel):
    app_name: str = "AstraMLOps"
    version: str = "1.0.0"
    api_key: str = os.getenv("ASTRAMLOPS_API_KEY", "demo-mlops-key")
    db_path: Path = Path(os.getenv("ASTRAMLOPS_DB_PATH", "storage/astramloops.sqlite"))
    artifact_store: Path = Path(os.getenv("ASTRAMLOPS_ARTIFACT_STORE", "storage/artifacts"))
    model_registry: Path = Path(os.getenv("ASTRAMLOPS_MODEL_REGISTRY", "models/registry"))
    active_model: Path = Path(os.getenv("ASTRAMLOPS_ACTIVE_MODEL", "models/registry/churn_model_v3.joblib"))
    log_path: Path = Path("results/logs/prediction_log.jsonl")

settings = Settings()
