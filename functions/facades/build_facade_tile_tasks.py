from collections.abc import Iterator

import numpy as np
import pandas as pd
import shapely

from classes.facade_tile_task import FacadeTileTask
from variables.facades import NEIGHBOUR_TOLERANCE_METERS, TILE_SIZE_METERS

NEIGHBOURING_TILE_OFFSETS = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)]


def build_facade_tile_tasks(existing_panden: pd.DataFrame) -> Iterator[FacadeTileTask]:
    pand_ids = existing_panden["BAGPandID"].to_numpy()
    footprint_wkb = existing_panden["PandGeometrieWkb"].to_numpy()
    bounds = shapely.bounds(shapely.from_wkb(footprint_wkb))
    tile_x = ((bounds[:, 0] + bounds[:, 2]) / 2 // TILE_SIZE_METERS).astype(int)
    tile_y = ((bounds[:, 1] + bounds[:, 3]) / 2 // TILE_SIZE_METERS).astype(int)
    tiles = pd.Series(np.arange(len(pand_ids))).groupby([tile_x, tile_y]).indices

    for (tile_column, tile_row), target_indices in tiles.items():
        nearby_indices = np.concatenate([
            tiles.get((tile_column + dx, tile_row + dy), np.empty(0, dtype=int))
            for dx, dy in NEIGHBOURING_TILE_OFFSETS
        ])
        target_bounds = bounds[target_indices]
        search_area = (
            target_bounds[:, 0].min() - NEIGHBOUR_TOLERANCE_METERS,
            target_bounds[:, 1].min() - NEIGHBOUR_TOLERANCE_METERS,
            target_bounds[:, 2].max() + NEIGHBOUR_TOLERANCE_METERS,
            target_bounds[:, 3].max() + NEIGHBOUR_TOLERANCE_METERS,
        )
        nearby_bounds = bounds[nearby_indices]
        is_candidate = (
            (nearby_bounds[:, 2] >= search_area[0]) & (nearby_bounds[:, 0] <= search_area[2])
            & (nearby_bounds[:, 3] >= search_area[1]) & (nearby_bounds[:, 1] <= search_area[3])
        )
        candidate_indices = nearby_indices[is_candidate]
        yield FacadeTileTask(
            target_ids=pand_ids[target_indices],
            target_wkb=footprint_wkb[target_indices],
            candidate_ids=pand_ids[candidate_indices],
            candidate_wkb=footprint_wkb[candidate_indices],
        )
