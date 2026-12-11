import pandas as pd


def add_derived_building_features(dwellings: pd.DataFrame) -> pd.DataFrame:
    return dwellings.assign(
        PandGeschatteBouwlagen=dwellings["PandTotaleVboOppervlakte"] / dwellings["PandGrondoppervlakte"],
        VboAandeelVanPand=dwellings["VboOppervlakte"] / dwellings["PandTotaleVboOppervlakte"],
        Pand3dBuitenmuurPerWoning=dwellings["Pand3dBuitenmuurOppervlakte"] / dwellings["PandAantalWoningen"].clip(lower=1),
    )
