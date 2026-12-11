from shapely import Polygon

from functions.bag.to_planar_coordinates import to_planar_coordinates


def build_footprint(exterior_pos_list: str | None, interior_pos_lists: list[str]) -> Polygon | None:
    if not exterior_pos_list:
        return None
    return Polygon(
        to_planar_coordinates(exterior_pos_list),
        [to_planar_coordinates(interior) for interior in interior_pos_lists],
    )
