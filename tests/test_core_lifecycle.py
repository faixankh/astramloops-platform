from pathlib import Path
import sys
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
from pathlib import Path
import json
import pandas as pd
from backend.app.ml.validation import validate_dataset
from backend.app.ml.drift import run_drift_report
from backend.app.services.retraining import decide_retraining


def test_dataset_validation_passes():
    assert Path('data/processed/training.csv').exists()
    checks = validate_dataset('data/processed/training.csv')
    assert checks['row_count'] > 100
    assert checks['missing_required_columns'] == []


def test_drift_report_generates(tmp_path):
    out = tmp_path / 'drift.json'
    report = run_drift_report('data/processed/reference.csv', 'data/processed/current.csv', str(out))
    assert out.exists()
    assert report['aggregate_score'] >= 0
    assert 'feature_scores' in report


def test_retraining_decision_shape():
    decision = decide_retraining()
    assert 'should_retrain' in decision
    assert isinstance(decision['reasons'], list)
