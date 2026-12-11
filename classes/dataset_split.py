from dataclasses import dataclass

import pandas as pd


@dataclass(frozen=True)
class DatasetSplit:
    train_features: pd.DataFrame
    test_features: pd.DataFrame
    train_target: pd.Series
    test_target: pd.Series
