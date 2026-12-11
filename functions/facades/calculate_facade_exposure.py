import os
from multiprocessing import Pool

import pandas as pd

from functions.facades.build_facade_tile_tasks import build_facade_tile_tasks
from functions.facades.calculate_tile_facade_exposure import calculate_tile_facade_exposure
from variables.bag import NONEXISTENT_PAND_STATUSES


def calculate_facade_exposure(panden: pd.DataFrame) -> pd.DataFrame:
    is_existing = ~panden["PandStatus"].isin(NONEXISTENT_PAND_STATUSES)
    has_footprint = panden["PandGeometrieWkb"].notna() & (panden["PandGrondoppervlakte"] > 0)
    existing_panden = panden[is_existing & has_footprint]

    print(f"Calculating facade exposure for {len(existing_panden):,} buildings...")
    tile_results = []
    with Pool(os.cpu_count()) as pool:
        for tile_result in pool.imap_unordered(
            calculate_tile_facade_exposure, build_facade_tile_tasks(existing_panden), chunksize=8
        ):
            tile_results.append(tile_result)
            if len(tile_results) % 2000 == 0:
                print(f"  {len(tile_results):,} tiles done", flush=True)
    return pd.concat(tile_results, ignore_index=True)
