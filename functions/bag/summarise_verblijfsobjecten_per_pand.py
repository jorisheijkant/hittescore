import pandas as pd

from variables.bag import NONEXISTENT_VERBLIJFSOBJECT_STATUSES


def summarise_verblijfsobjecten_per_pand(verblijfsobjecten: pd.DataFrame) -> pd.DataFrame:
    is_existing = ~verblijfsobjecten["VboStatus"].isin(NONEXISTENT_VERBLIJFSOBJECT_STATUSES)
    return verblijfsobjecten[is_existing].groupby("BAGPandID").agg(
        PandAantalWoningen=("VboHeeftWoonfunctie", "sum"),
        PandAantalVerblijfsobjecten=("BAGVerblijfsobjectID", "size"),
        PandTotaleVboOppervlakte=("VboOppervlakte", "sum"),
    ).reset_index()
