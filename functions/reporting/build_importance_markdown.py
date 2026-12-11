import pandas as pd

from functions.reporting.format_markdown_table import format_markdown_table
from functions.reporting.pivot_importance import pivot_importance


def build_importance_markdown(importances: pd.DataFrame) -> str:
    source_table = pivot_importance(importances, "bron").map(lambda value: f"{value:.3f}").reset_index()
    feature_table = pivot_importance(importances, "feature").map(lambda value: f"{value:.4f}").reset_index()
    return "\n".join([
        "# Feature importance",
        "",
        "Permutation importance: how much worse the model gets when a feature or group of features is shuffled. "
        "For regressors this is the increase in MAE, for classifiers the decrease in macro-F1.",
        "",
        "## Per data source (features shuffled together)",
        "",
        format_markdown_table(source_table),
        "",
        "## Per feature",
        "",
        format_markdown_table(feature_table),
        "",
    ])
