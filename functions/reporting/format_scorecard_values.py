import pandas as pd

from variables.dataset import CLASS_SCORE_COLUMNS

SCORE_COLUMNS = ["MAE", "RMSE", "R2", "class_accuracy", "class_macro_F1", *CLASS_SCORE_COLUMNS]
DURATION_COLUMNS = ["fit_seconds", "predict_seconds"]


def format_scorecard_values(scorecard: pd.DataFrame) -> pd.DataFrame:
    formatted = scorecard.copy()
    for column in SCORE_COLUMNS:
        formatted[column] = formatted[column].map(lambda value: "" if pd.isna(value) else f"{value:.3f}")
    for column in DURATION_COLUMNS:
        formatted[column] = formatted[column].map(lambda value: f"{value:.1f}")
    formatted["train_rows"] = formatted["train_rows"].map(lambda value: f"{value:,}")
    return formatted
