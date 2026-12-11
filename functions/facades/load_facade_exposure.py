from pathlib import Path

import pandas as pd

from functions.facades.calculate_facade_exposure import calculate_facade_exposure


def load_facade_exposure(panden: pd.DataFrame, cache_path: Path, should_refresh_cache: bool) -> pd.DataFrame:
    if cache_path.exists() and not should_refresh_cache:
        print(f"Loading cached facade exposure from {cache_path.name}")
        return pd.read_pickle(cache_path)

    facade_exposure = calculate_facade_exposure(panden)
    facade_exposure.to_pickle(cache_path)
    return facade_exposure
