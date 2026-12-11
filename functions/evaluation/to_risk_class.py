import numpy as np
import pandas as pd

from variables.dataset import RISK_CLASS_BOUNDARIES, RISK_CLASS_LABELS


def to_risk_class(tojuli_values) -> np.ndarray:
    risk_classes = pd.cut(tojuli_values, bins=RISK_CLASS_BOUNDARIES, labels=RISK_CLASS_LABELS)
    return np.asarray(risk_classes.astype(str))
