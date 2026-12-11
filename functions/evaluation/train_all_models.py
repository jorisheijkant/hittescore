from pathlib import Path

import joblib
import pandas as pd

from classes.dataset_split import DatasetSplit
from classes.model_spec import ModelSpec
from classes.trained_model import TrainedModel
from functions.evaluation.evaluate_model import evaluate_model
from functions.explaining.explain_model import explain_model


def train_all_models(
    model_specs: list[ModelSpec], split: DatasetSplit, models_dir: Path
) -> tuple[list[dict], list[pd.DataFrame]]:
    all_scores, all_importances = [], []
    for spec in model_specs:
        print(f"Training {spec.name}...", flush=True)
        pipeline, scores = evaluate_model(spec, split)
        joblib.dump(pipeline, models_dir / f"{spec.name}.joblib", compress=3)
        all_scores.append(scores)
        print(f"  F1={scores['class_macro_F1']:.3f} MAE={scores.get('MAE', float('nan')):.3f} "
              f"fit={scores['fit_seconds']:.1f}s")
        all_importances.append(explain_model(TrainedModel(spec, pipeline), split))
    return all_scores, all_importances
