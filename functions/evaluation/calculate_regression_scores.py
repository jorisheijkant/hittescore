from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error

from functions.evaluation.calculate_class_scores import calculate_class_scores
from functions.evaluation.to_risk_class import to_risk_class


def calculate_regression_scores(true_values, predicted_values) -> dict:
    return {
        "MAE": mean_absolute_error(true_values, predicted_values),
        "RMSE": root_mean_squared_error(true_values, predicted_values),
        "R2": r2_score(true_values, predicted_values),
        **calculate_class_scores(to_risk_class(true_values), to_risk_class(predicted_values)),
    }
