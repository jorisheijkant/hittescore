from pathlib import Path

import pandas as pd

from functions.bag3d.build_3dbag_features import build_3dbag_features


def load_3dbag_features(gpkg_path: Path, cache_path: Path, should_refresh_cache: bool) -> pd.DataFrame:
    if cache_path.exists() and not should_refresh_cache:
        print(f"Loading cached 3D BAG features from {cache_path.name}")
        return pd.read_pickle(cache_path)

    bag3d_features = build_3dbag_features(gpkg_path)
    bag3d_features.to_pickle(cache_path)
    return bag3d_features
