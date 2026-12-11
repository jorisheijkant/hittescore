from lxml import etree

from functions.bag.is_current_record import is_current_record
from variables.bag import BAG_NAMESPACES, RESIDENTIAL_USE


def parse_verblijfsobject(record: etree._Element) -> dict | None:
    if not is_current_record(record):
        return None

    uses = [use.text for use in record.findall("Objecten:gebruiksdoel", BAG_NAMESPACES)]
    position = record.findtext("Objecten:geometrie/Objecten:punt/gml:Point/gml:pos", None, BAG_NAMESPACES)
    x_coordinate, y_coordinate = position.split()[:2] if position else (None, None)
    return {
        "BAGVerblijfsobjectID": record.findtext("Objecten:identificatie", None, BAG_NAMESPACES),
        "BAGPandID": record.findtext("Objecten:maaktDeelUitVan/Objecten-ref:PandRef", None, BAG_NAMESPACES),
        "VboOppervlakte": float(record.findtext("Objecten:oppervlakte", "nan", BAG_NAMESPACES)),
        "VboX": float(x_coordinate) if x_coordinate else None,
        "VboY": float(y_coordinate) if y_coordinate else None,
        "VboAantalGebruiksdoelen": len(uses),
        "VboHeeftWoonfunctie": RESIDENTIAL_USE in uses,
        "VboStatus": record.findtext("Objecten:status", None, BAG_NAMESPACES),
    }
