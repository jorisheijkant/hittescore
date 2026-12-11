from pathlib import Path

import pandas as pd

from functions.bag3d.open_geopackage import open_geopackage
from functions.bag3d.summarise_roof_surfaces import summarise_roof_surfaces
from variables.bag3d import SQL_CHUNK_SIZE


def read_3dbag_roof_orientation(gpkg_path: Path) -> pd.DataFrame:
    print("Reading 3D BAG roof surfaces (about 30 million)...")
    query = "SELECT identificatie, b3_azimut, b3_hellingshoek, geom FROM lod22_2d"
    with open_geopackage(gpkg_path) as connection:
        chunk_summaries = [
            summarise_roof_surfaces(chunk)
            for chunk in pd.read_sql(query, connection, chunksize=SQL_CHUNK_SIZE)
        ]
    roof_totals = pd.concat(chunk_summaries).groupby(level=0).sum()
    return pd.DataFrame({
        "Pand3dDakZuidAandeel": roof_totals["south_sloped_area"] / roof_totals["area"],
        "Pand3dDakHelling": roof_totals["slope_times_area"] / roof_totals["area"],
    }).reset_index()
