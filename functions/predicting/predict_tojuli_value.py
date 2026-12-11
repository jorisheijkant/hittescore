import pandas as pd
from sklearn.pipeline import Pipeline

from functions.evaluation.to_risk_class import to_risk_class


def predict_tojuli_value(pipeline: Pipeline, features: pd.DataFrame) -> pd.DataFrame:
    predicted_values = pipeline.predict(features).clip(min=0)
    return pd.DataFrame({
        "TOjuliVoorspeld": predicted_values,
        "RisicoklasseVoorspeld": to_risk_class(predicted_values),
    }, index=features.index)
