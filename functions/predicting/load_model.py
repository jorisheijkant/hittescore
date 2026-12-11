from pathlib import Path

import joblib
from sklearn.pipeline import Pipeline


def load_model(models_dir: Path, model_name: str) -> Pipeline:
    model_path = models_dir / f"{model_name}.joblib"
    if not model_path.exists():
        raise SystemExit(f"{model_path.name} not found, run train_models.py first")
    print(f"Loading model {model_path.name}")
    return joblib.load(model_path)
