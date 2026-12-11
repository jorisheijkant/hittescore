import pandas as pd


def attach_pand_features(panden: pd.DataFrame, feature_tables: list[pd.DataFrame]) -> pd.DataFrame:
    panden_with_features = panden.drop(columns="PandGeometrieWkb")
    for feature_table in feature_tables:
        panden_with_features = panden_with_features.merge(feature_table, on="BAGPandID", how="left")
    return panden_with_features
