import pandas as pd

from classes.dataset_split import DatasetSplit
from classes.trained_model import TrainedModel
from functions.explaining.calculate_permutation_importance import calculate_permutation_importance
from variables.dataset import ALL_FEATURES
from variables.explaining import FEATURE_SOURCES


def explain_model(model: TrainedModel, split: DatasetSplit) -> pd.DataFrame:
    print(f"  Calculating permutation importance for {model.spec.name}...", flush=True)
    feature_importance = calculate_permutation_importance(
        model, split, {feature: [feature] for feature in ALL_FEATURES}
    ).assign(level="feature")
    source_importance = calculate_permutation_importance(model, split, FEATURE_SOURCES).assign(level="bron")
    return pd.concat([feature_importance, source_importance], ignore_index=True)
