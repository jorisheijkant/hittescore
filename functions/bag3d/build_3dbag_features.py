from pathlib import Path

import pandas as pd

from functions.bag3d.read_3dbag_panden import read_3dbag_panden
from functions.bag3d.read_3dbag_roof_heights import read_3dbag_roof_heights
from functions.bag3d.read_3dbag_roof_orientation import read_3dbag_roof_orientation


def build_3dbag_features(gpkg_path: Path) -> pd.DataFrame:
    panden = (
        read_3dbag_panden(gpkg_path)
        .merge(read_3dbag_roof_heights(gpkg_path), on="BAGPandID", how="left")
        .merge(read_3dbag_roof_orientation(gpkg_path), on="BAGPandID", how="left")
    )
    wall_area = panden["Pand3dBuitenmuurOppervlakte"] + panden["Pand3dScheidingsmuurOppervlakte"]
    roof_area = panden["Pand3dDakPlatOppervlakte"] + panden["Pand3dDakSchuinOppervlakte"]
    return panden.assign(
        Pand3dHoogte=panden["Pand3dDakhoogte"] - panden["Pand3dMaaiveld"],
        Pand3dScheidingsmuurAandeel=panden["Pand3dScheidingsmuurOppervlakte"] / wall_area,
        Pand3dDakPlatAandeel=panden["Pand3dDakPlatOppervlakte"] / roof_area,
    ).drop(columns=["Pand3dDakhoogte", "Pand3dMaaiveld", "Pand3dDakSchuinOppervlakte"])
