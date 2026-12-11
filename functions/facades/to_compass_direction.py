import numpy as np

from variables.facades import COMPASS_DIRECTIONS, COMPASS_SECTOR_DEGREES


def to_compass_direction(azimuths_in_degrees: np.ndarray) -> np.ndarray:
    half_sector = COMPASS_SECTOR_DEGREES / 2
    sector_numbers = ((azimuths_in_degrees + half_sector) % 360 // COMPASS_SECTOR_DEGREES).astype(int)
    return np.array(COMPASS_DIRECTIONS)[sector_numbers]
