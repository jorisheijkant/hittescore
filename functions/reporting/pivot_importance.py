import pandas as pd


def pivot_importance(importances: pd.DataFrame, level: str) -> pd.DataFrame:
    pivoted = importances[importances["level"] == level].pivot(index="name", columns="model", values="importance")
    return pivoted.loc[pivoted.mean(axis=1).sort_values(ascending=False).index]
