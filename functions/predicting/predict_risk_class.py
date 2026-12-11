import numpy as np
import pandas as pd
from sklearn.pipeline import Pipeline

from functions.predicting.choose_risk_class import choose_risk_class


def predict_risk_class(pipeline: Pipeline, features: pd.DataFrame, high_risk_threshold: float) -> pd.DataFrame:
    probabilities = pipeline.predict_proba(features)
    class_labels = pipeline.classes_
    chosen_indices = choose_risk_class(probabilities, class_labels, high_risk_threshold)
    return pd.DataFrame({
        "TOjuliVoorspeld": float("nan"),
        "RisicoklasseVoorspeld": class_labels[chosen_indices],
        "RisicoklasseKans": probabilities[np.arange(len(probabilities)), chosen_indices],
        **{f"Kans{label.capitalize()}": probabilities[:, index] for index, label in enumerate(class_labels)},
    }, index=features.index)
