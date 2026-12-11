import math

import numpy as np
from shapely import Polygon

EMPTY_FOOTPRINT_METRICS = {
    "PandGrondoppervlakte": None,
    "PandOmtrek": None,
    "PandVormfactor": None,
    "PandLengteBreedteVerhouding": None,
    "PandLengteasSin": None,
    "PandLengteasCos": None,
}


def calculate_footprint_metrics(footprint: Polygon | None) -> dict:
    if footprint is None or footprint.area <= 0:
        return EMPTY_FOOTPRINT_METRICS

    bounding_rectangle = footprint.minimum_rotated_rectangle
    if not isinstance(bounding_rectangle, Polygon):
        return EMPTY_FOOTPRINT_METRICS

    corners = np.array(bounding_rectangle.exterior.coords)[:3]
    first_side, second_side = corners[1] - corners[0], corners[2] - corners[1]
    long_side, short_side = sorted([first_side, second_side], key=np.linalg.norm, reverse=True)
    long_axis_angle = math.atan2(long_side[1], long_side[0])
    return {
        "PandGrondoppervlakte": footprint.area,
        "PandOmtrek": footprint.length,
        "PandVormfactor": footprint.length / math.sqrt(footprint.area),
        "PandLengteBreedteVerhouding": np.linalg.norm(long_side) / max(np.linalg.norm(short_side), 0.01),
        "PandLengteasSin": math.sin(2 * long_axis_angle),
        "PandLengteasCos": math.cos(2 * long_axis_angle),
    }
