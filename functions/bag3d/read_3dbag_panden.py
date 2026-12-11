from pathlib import Path

import pandas as pd

from functions.bag3d.open_geopackage import open_geopackage
from functions.bag3d.strip_pand_prefix import strip_pand_prefix
from variables.bag3d import PAND_ATTRIBUTE_COLUMNS, SQL_CHUNK_SIZE


def read_3dbag_panden(gpkg_path: Path) -> pd.DataFrame:
    print("Reading 3D BAG building attributes...")
    query = f"SELECT identificatie, {', '.join(PAND_ATTRIBUTE_COLUMNS)} FROM pand"
    with open_geopackage(gpkg_path) as connection:
        chunks = pd.read_sql(query, connection, chunksize=SQL_CHUNK_SIZE)
        panden = pd.concat(chunks, ignore_index=True)
    return (
        panden.rename(columns=PAND_ATTRIBUTE_COLUMNS)
        .assign(BAGPandID=strip_pand_prefix(panden["identificatie"]))
        .drop(columns="identificatie")
        .drop_duplicates("BAGPandID")
    )
