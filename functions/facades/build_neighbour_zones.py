import numpy as np
import shapely

from classes.facade_tile_task import FacadeTileTask
from variables.facades import NEIGHBOUR_TOLERANCE_METERS


def build_neighbour_zones(task: FacadeTileTask, targets: np.ndarray, candidates: np.ndarray) -> np.ndarray:
    tree = shapely.STRtree(candidates)
    target_index, candidate_index = tree.query(
        shapely.buffer(targets, NEIGHBOUR_TOLERANCE_METERS), predicate="intersects"
    )
    is_other_building = task.target_ids[target_index] != task.candidate_ids[candidate_index]
    target_index, candidate_index = target_index[is_other_building], candidate_index[is_other_building]

    sort_order = np.argsort(target_index, kind="stable")
    target_index, candidate_index = target_index[sort_order], candidate_index[sort_order]
    targets_with_neighbours, group_starts = np.unique(target_index, return_index=True)
    neighbour_groups = np.split(candidate_index, group_starts[1:])

    neighbour_zones = np.full(len(targets), None, dtype=object)
    for target, neighbour_indices in zip(targets_with_neighbours, neighbour_groups):
        neighbour_union = shapely.union_all(candidates[neighbour_indices])
        neighbour_zones[target] = shapely.buffer(neighbour_union, NEIGHBOUR_TOLERANCE_METERS)
    return neighbour_zones
