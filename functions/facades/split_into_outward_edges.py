import numpy as np
import shapely
from shapely import Polygon


def split_into_outward_edges(footprint: Polygon) -> tuple[np.ndarray, np.ndarray]:
    corners = np.array(footprint.exterior.coords)[:, :2]
    is_clockwise = np.sum((corners[1:, 0] - corners[:-1, 0]) * (corners[1:, 1] + corners[:-1, 1])) > 0
    if is_clockwise:
        corners = corners[::-1]

    edge_vectors = corners[1:] - corners[:-1]
    edges = shapely.linestrings(np.stack([corners[:-1], corners[1:]], axis=1))
    outward_normal_x, outward_normal_y = edge_vectors[:, 1], -edge_vectors[:, 0]
    azimuths_in_degrees = np.degrees(np.arctan2(outward_normal_x, outward_normal_y)) % 360
    return edges, azimuths_in_degrees
