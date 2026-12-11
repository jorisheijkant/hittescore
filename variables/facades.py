TILE_SIZE_METERS = 1000
NEIGHBOUR_TOLERANCE_METERS = 0.3
MIN_SHARED_EDGE_METERS = 1.0

COMPASS_DIRECTIONS = ["Noord", "Oost", "Zuid", "West"]
COMPASS_SECTOR_DEGREES = 90

FACADE_COLUMNS = [
    *[f"PandGevelOpen{direction}" for direction in COMPASS_DIRECTIONS],
    "PandGevelOpenTotaal",
    "PandGevelGedeeldAandeel",
    "PandGevelZuidAandeel",
    "PandGevelWestAandeel",
]
