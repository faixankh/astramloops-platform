# Reproducibility Report

Run the following commands from the repository root:

```bash
python scripts/seed_platform.py
python pipelines/train_model.py
python pipelines/batch_inference.py
python pipelines/run_drift_report.py
python pipelines/canary_simulation.py
python pipelines/retraining_trigger.py
python scripts/generate_evidence_assets.py
pytest -q
```

Expected outputs are written to `data/processed`, `models/registry`, `storage/artifacts`, and `results`. The project uses deterministic random seeds for stable evidence generation.
