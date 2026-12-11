import numpy as np


def to_planar_coordinates(pos_list: str) -> np.ndarray:
    return np.array(pos_list.split(), dtype=float).reshape(-1, 3)[:, :2]
