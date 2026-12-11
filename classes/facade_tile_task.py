from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class FacadeTileTask:
    target_ids: np.ndarray
    target_wkb: np.ndarray
    candidate_ids: np.ndarray
    candidate_wkb: np.ndarray
