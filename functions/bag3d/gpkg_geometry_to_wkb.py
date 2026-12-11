from variables.bag3d import GPKG_ENVELOPE_BYTES, GPKG_HEADER_BYTES


def gpkg_geometry_to_wkb(gpkg_geometry: bytes) -> bytes:
    envelope_indicator = (gpkg_geometry[3] >> 1) & 0b111
    return gpkg_geometry[GPKG_HEADER_BYTES + GPKG_ENVELOPE_BYTES[envelope_indicator]:]
