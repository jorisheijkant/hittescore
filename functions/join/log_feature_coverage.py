import pandas as pd

from variables.dataset import ALL_FEATURES, TARGET_COLUMN


def log_feature_coverage(dwellings: pd.DataFrame) -> None:
    has_target = dwellings[TARGET_COLUMN].notna()
    print(f"Dwellings with TOjuli: {has_target.sum():,}, without: {(~has_target).sum():,}")
    print("Share of filled values per feature (with TOjuli / without TOjuli):")
    for feature in ALL_FEATURES:
        is_filled = dwellings[feature].notna()
        print(f"  {feature:<30} {is_filled[has_target].mean():.3f} / {is_filled[~has_target].mean():.3f}")
