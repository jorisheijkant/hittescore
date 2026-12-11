import numpy as np
import pandas as pd

from classes.dataset_split import DatasetSplit
from classes.trained_model import TrainedModel
from functions.explaining.measure_model_error import measure_model_error
from variables.explaining import IMPORTANCE_RANDOM_STATE, IMPORTANCE_REPEATS, IMPORTANCE_SAMPLE_SIZE


def calculate_permutation_importance(
    model: TrainedModel, split: DatasetSplit, column_groups: dict[str, list[str]]
) -> pd.DataFrame:
    features = split.test_features.head(IMPORTANCE_SAMPLE_SIZE)
    target = split.test_target.head(IMPORTANCE_SAMPLE_SIZE)
    baseline_error = measure_model_error(model, features, target)
    random_generator = np.random.default_rng(IMPORTANCE_RANDOM_STATE)

    importances = []
    for group_name, columns in column_groups.items():
        error_increases = []
        for _ in range(IMPORTANCE_REPEATS):
            shuffled_rows = random_generator.permutation(len(features))
            shuffled_features = features.assign(
                **{column: features[column].to_numpy()[shuffled_rows] for column in columns}
            )
            error_increases.append(measure_model_error(model, shuffled_features, target) - baseline_error)
        importances.append({
            "name": group_name,
            "importance": np.mean(error_increases),
            "importance_std": np.std(error_increases),
        })
    return pd.DataFrame(importances).assign(model=model.spec.name)
