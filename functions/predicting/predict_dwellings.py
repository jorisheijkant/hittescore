from functools import partial

import pandas as pd
from sklearn.base import is_classifier
from sklearn.pipeline import Pipeline

from functions.data.normalise_missing_categories import normalise_missing_categories
from functions.predicting.predict_risk_class import predict_risk_class
from functions.predicting.predict_tojuli_value import predict_tojuli_value
from variables.dataset import ALL_FEATURES

PREDICTION_BATCH_SIZE = 250_000


def predict_dwellings(pipeline: Pipeline, dwellings: pd.DataFrame, high_risk_threshold: float) -> pd.DataFrame:
    if is_classifier(pipeline):
        predict_batch = partial(predict_risk_class, high_risk_threshold=high_risk_threshold)
    else:
        predict_batch = predict_tojuli_value
    features = normalise_missing_categories(dwellings)[ALL_FEATURES]
    batch_predictions = []
    for batch_start in range(0, len(features), PREDICTION_BATCH_SIZE):
        batch_predictions.append(predict_batch(pipeline, features.iloc[batch_start:batch_start + PREDICTION_BATCH_SIZE]))
        print(f"  {min(batch_start + PREDICTION_BATCH_SIZE, len(features)):,}/{len(features):,} dwellings", flush=True)
    return pd.concat(batch_predictions)
