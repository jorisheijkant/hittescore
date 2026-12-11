import numpy as np
import pandas as pd
import shapely

from functions.bag3d.gpkg_geometry_to_wkb import gpkg_geometry_to_wkb
from functions.bag3d.strip_pand_prefix import strip_pand_prefix
from functions.facades.to_compass_direction import to_compass_direction
from variables.bag3d import SLOPED_ROOF_MIN_DEGREES


def summarise_roof_surfaces(roof_surfaces: pd.DataFrame) -> pd.DataFrame:
    surface_areas = shapely.area(shapely.from_wkb([gpkg_geometry_to_wkb(geometry) for geometry in roof_surfaces["geom"]]))
    is_sloped = roof_surfaces["b3_hellingshoek"].to_numpy() >= SLOPED_ROOF_MIN_DEGREES
    faces_south = to_compass_direction(roof_surfaces["b3_azimut"].fillna(0).to_numpy()) == "Zuid"
    weighted_surfaces = pd.DataFrame({
        "BAGPandID": strip_pand_prefix(roof_surfaces["identificatie"]),
        "area": surface_areas,
        "south_sloped_area": np.where(is_sloped & faces_south, surface_areas, 0),
        "slope_times_area": roof_surfaces["b3_hellingshoek"].fillna(0).to_numpy() * surface_areas,
    })
    return weighted_surfaces.groupby("BAGPandID")[["area", "south_sloped_area", "slope_times_area"]].sum()
