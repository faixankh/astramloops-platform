import sqlite3
from pathlib import Path
from backend.app.core.config import settings

SCHEMA = """
CREATE TABLE IF NOT EXISTS experiments (
  run_id TEXT PRIMARY KEY,
  model_name TEXT NOT NULL,
  model_version TEXT NOT NULL,
  started_at TEXT NOT NULL,
  metrics_json TEXT NOT NULL,
  params_json TEXT NOT NULL,
  artifact_path TEXT NOT NULL,
  status TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS model_registry (
  model_version TEXT PRIMARY KEY,
  model_name TEXT NOT NULL,
  stage TEXT NOT NULL,
  metric_auc REAL NOT NULL,
  metric_f1 REAL NOT NULL,
  artifact_path TEXT NOT NULL,
  created_at TEXT NOT NULL,
  model_card_path TEXT
);
CREATE TABLE IF NOT EXISTS predictions (
  prediction_id TEXT PRIMARY KEY,
  model_version TEXT NOT NULL,
  created_at TEXT NOT NULL,
  route TEXT NOT NULL,
  features_json TEXT NOT NULL,
  prediction INTEGER NOT NULL,
  probability REAL NOT NULL,
  latency_ms REAL NOT NULL
);
CREATE TABLE IF NOT EXISTS drift_reports (
  report_id TEXT PRIMARY KEY,
  created_at TEXT NOT NULL,
  reference_path TEXT NOT NULL,
  current_path TEXT NOT NULL,
  aggregate_score REAL NOT NULL,
  status TEXT NOT NULL,
  report_path TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS deployments (
  deployment_id TEXT PRIMARY KEY,
  created_at TEXT NOT NULL,
  stable_version TEXT NOT NULL,
  candidate_version TEXT NOT NULL,
  traffic_candidate_pct REAL NOT NULL,
  status TEXT NOT NULL,
  metrics_json TEXT NOT NULL
);
"""

def connect() -> sqlite3.Connection:
    settings.db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(settings.db_path)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    conn.commit()
    return conn

def upsert(table: str, payload: dict, key: str) -> None:
    conn = connect()
    cols = list(payload.keys())
    placeholders = ",".join(["?"] * len(cols))
    assignments = ",".join([f"{c}=excluded.{c}" for c in cols if c != key])
    sql = f"INSERT INTO {table} ({','.join(cols)}) VALUES ({placeholders}) ON CONFLICT({key}) DO UPDATE SET {assignments}"
    conn.execute(sql, [payload[c] for c in cols])
    conn.commit()
    conn.close()

def fetch_all(table: str) -> list[dict]:
    conn = connect()
    rows = [dict(r) for r in conn.execute(f"SELECT * FROM {table}")]
    conn.close()
    return rows
