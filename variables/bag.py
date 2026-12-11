BAG_NAMESPACES = {
    "Objecten": "www.kadaster.nl/schemas/lvbag/imbag/objecten/v20200601",
    "Objecten-ref": "www.kadaster.nl/schemas/lvbag/imbag/objecten-ref/v20200601",
    "Historie": "www.kadaster.nl/schemas/lvbag/imbag/historie/v20200601",
    "gml": "http://www.opengis.net/gml/3.2",
}

VERBLIJFSOBJECT_TAG = f"{{{BAG_NAMESPACES['Objecten']}}}Verblijfsobject"
PAND_TAG = f"{{{BAG_NAMESPACES['Objecten']}}}Pand"

RESIDENTIAL_USE = "woonfunctie"

NONEXISTENT_PAND_STATUSES = [
    "Pand gesloopt",
    "Niet gerealiseerd pand",
    "Pand ten onrechte opgevoerd",
    "Bouwvergunning verleend",
]

NONEXISTENT_VERBLIJFSOBJECT_STATUSES = [
    "Verblijfsobject ingetrokken",
    "Niet gerealiseerd verblijfsobject",
    "Verblijfsobject ten onrechte opgevoerd",
]
