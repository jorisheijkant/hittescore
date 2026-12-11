import pandas as pd
from sklearn.metrics import f1_score, mean_absolute_error

from classes.trained_model import TrainedModel
from functions.evaluation.to_risk_class import to_risk_class


def measure_model_error(model: TrainedModel, features: pd.DataFrame, target: pd.Series) -> float:
    predictions = model.pipeline.predict(features)
    if model.spec.is_classifier:
        return 1 - f1_score(to_risk_class(target), predictions, average="macro")
    return mean_absolute_error(target, predictions)
