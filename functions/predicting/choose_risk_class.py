import numpy as np

from variables.dataset import HIGH_RISK_LABEL


def choose_risk_class(probabilities: np.ndarray, class_labels: np.ndarray, high_risk_threshold: float) -> np.ndarray:
    high_risk_index = list(class_labels).index(HIGH_RISK_LABEL)
    most_likely_indices = probabilities.argmax(axis=1)
    is_high_risk = probabilities[:, high_risk_index] >= high_risk_threshold
    return np.where(is_high_risk, high_risk_index, most_likely_indices)
