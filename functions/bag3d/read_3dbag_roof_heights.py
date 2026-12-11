from pathlib import Path

import pandas as pd

from functions.bag3d.open_geopackage import open_geopackage
from functions.bag3d.strip_pand_prefix import strip_pand_prefix
from variables.bag3d import SQL_CHUNK_SIZE


def read_3dbag_roof_heights(gpkg_path: Path) -> pd.DataFrame:
    print("Reading 3D BAG roof heights...")
    with open_geopackage(gpkg_path) as connection:
        chunks = pd.read_sql("SELECT identificatie, b3_h_70p FROM lod12_2d", connection, chunksize=SQL_CHUNK_SIZE)
        building_parts = pd.concat(chunks, ignore_index=True)
    return (
        building_parts.assign(BAGPandID=strip_pand_prefix(building_parts["identificatie"]))
        .groupby("BAGPandID")
        .agg(Pand3dDakhoogte=("b3_h_70p", "max"))
        .reset_index()
    )
