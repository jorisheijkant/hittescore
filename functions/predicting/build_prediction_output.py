import numpy as np
import pandas as pd

from functions.evaluation.to_risk_class import to_risk_class
from variables.dataset import TARGET_COLUMN, VALID_RANGES
from variables.predicting import OUTPUT_COLUMNS


def build_prediction_output(dwellings: pd.DataFrame, predictions: pd.DataFrame) -> pd.DataFrame:
    measured_values = dwellings[TARGET_COLUMN].where(dwellings[TARGET_COLUMN].between(*VALID_RANGES[TARGET_COLUMN]))
    has_measured_value = measured_values.notna()
    return dwellings[OUTPUT_COLUMNS].assign(
        TOjuliLabel=measured_values,
        **predictions,
        TOjuliBron=np.where(has_measured_value, "energielabel", "model"),
        Risicoklasse=np.where(has_measured_value, to_risk_class(measured_values), predictions["RisicoklasseVoorspeld"]),
    )
