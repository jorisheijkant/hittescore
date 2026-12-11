import numpy as np
import pandas as pd
import shapely

from classes.facade_tile_task import FacadeTileTask
from functions.facades.build_neighbour_zones import build_neighbour_zones
from functions.facades.split_into_outward_edges import split_into_outward_edges
from functions.facades.to_compass_direction import to_compass_direction
from variables.facades import COMPASS_DIRECTIONS, MIN_SHARED_EDGE_METERS


def calculate_tile_facade_exposure(task: FacadeTileTask) -> pd.DataFrame:
    targets = shapely.from_wkb(task.target_wkb)
    neighbour_zones = build_neighbour_zones(task, targets, shapely.from_wkb(task.candidate_wkb))

    edges_per_target = [split_into_outward_edges(target) for target in targets]
    edges = np.concatenate([edges for edges, _ in edges_per_target])
    azimuths = np.concatenate([azimuths for _, azimuths in edges_per_target])
    owners = np.repeat(np.arange(len(targets)), [len(edges) for edges, _ in edges_per_target])

    edge_lengths = shapely.length(edges)
    overlap_lengths = np.nan_to_num(shapely.length(shapely.intersection(edges, neighbour_zones[owners])))
    shared_lengths = np.where(overlap_lengths >= MIN_SHARED_EDGE_METERS, overlap_lengths, 0)
    edge_exposure = pd.DataFrame({
        "owner": owners,
        "direction": to_compass_direction(azimuths),
        "open_length": np.clip(edge_lengths - shared_lengths, 0, None),
        "shared_length": shared_lengths,
    })

    open_per_direction = edge_exposure.pivot_table(
        index="owner", columns="direction", values="open_length", aggfunc="sum", fill_value=0
    ).reindex(index=range(len(targets)), columns=COMPASS_DIRECTIONS, fill_value=0)
    shared_total = edge_exposure.groupby("owner")["shared_length"].sum().reindex(range(len(targets)), fill_value=0)
    open_total = open_per_direction.sum(axis=1)

    return pd.DataFrame({
        "BAGPandID": task.target_ids,
        **{f"PandGevelOpen{direction}": open_per_direction[direction].to_numpy() for direction in COMPASS_DIRECTIONS},
        "PandGevelOpenTotaal": open_total.to_numpy(),
        "PandGevelGedeeldAandeel": (shared_total / (shared_total + open_total)).to_numpy(),
        "PandGevelZuidAandeel": (open_per_direction["Zuid"] / open_total).to_numpy(),
        "PandGevelWestAandeel": (open_per_direction["West"] / open_total).to_numpy(),
    })
