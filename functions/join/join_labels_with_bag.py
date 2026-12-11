import pandas as pd

from functions.bag.summarise_verblijfsobjecten_per_pand import summarise_verblijfsobjecten_per_pand
from functions.join.add_derived_building_features import add_derived_building_features


def join_labels_with_bag(labels: pd.DataFrame, verblijfsobjecten: pd.DataFrame, panden: pd.DataFrame) -> pd.DataFrame:
    unique_verblijfsobjecten = verblijfsobjecten.drop_duplicates("BAGVerblijfsobjectID")
    panden_with_summary = panden.drop_duplicates("BAGPandID").merge(
        summarise_verblijfsobjecten_per_pand(unique_verblijfsobjecten), on="BAGPandID", how="left"
    )
    labels_with_verblijfsobject = labels.merge(unique_verblijfsobjecten, on="BAGVerblijfsobjectID", how="inner")
    joined_dwellings = labels_with_verblijfsobject.merge(panden_with_summary, on="BAGPandID", how="left")
    print(f"Joined {len(joined_dwellings):,} of {len(labels):,} labels with BAG verblijfsobjecten")
    return add_derived_building_features(joined_dwellings)
