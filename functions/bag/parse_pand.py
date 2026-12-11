import shapely
from lxml import etree

from functions.bag.build_footprint import build_footprint
from functions.bag.calculate_footprint_metrics import calculate_footprint_metrics
from functions.bag.is_current_record import is_current_record
from variables.bag import BAG_NAMESPACES


def parse_pand(record: etree._Element) -> dict | None:
    if not is_current_record(record):
        return None

    polygon = record.find("Objecten:geometrie/gml:Polygon", BAG_NAMESPACES)
    exterior = polygon.findtext("gml:exterior//gml:posList", None, BAG_NAMESPACES) if polygon is not None else None
    interiors = polygon.xpath("gml:interior//gml:posList/text()", namespaces=BAG_NAMESPACES) if polygon is not None else []
    footprint = build_footprint(exterior, interiors)
    construction_year = record.findtext("Objecten:oorspronkelijkBouwjaar", None, BAG_NAMESPACES)
    return {
        "BAGPandID": record.findtext("Objecten:identificatie", None, BAG_NAMESPACES),
        "PandBouwjaar": int(construction_year) if construction_year else None,
        "PandStatus": record.findtext("Objecten:status", None, BAG_NAMESPACES),
        "PandGeometrieWkb": shapely.to_wkb(footprint) if footprint is not None else None,
        **calculate_footprint_metrics(footprint),
    }
