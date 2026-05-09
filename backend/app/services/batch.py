from __future__ import annotations
from pathlib import Path
import pandas as pd
from backend.app.ml.inference import predict_one


def run_batch(input_path: str, output_path: str) -> dict:
    df = pd.read_csv(input_path)
    outputs = []
    for row in df.to_dict(orient="records"):
        result = predict_one(row, route="batch")
        outputs.append({**row, **result})
    out = pd.DataFrame(outputs)
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(output_path, index=False)
    return {"input_path": input_path, "output_path": output_path, "rows_scored": len(out), "positive_predictions": int(out["prediction"].sum())}
