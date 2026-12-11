from lxml import etree

from variables.bag import BAG_NAMESPACES


def is_current_record(record: etree._Element) -> bool:
    history = record.find("Objecten:voorkomen/Historie:Voorkomen", BAG_NAMESPACES)
    has_ended = history.find("Historie:eindGeldigheid", BAG_NAMESPACES) is not None
    is_superseded = history.find("Historie:eindRegistratie", BAG_NAMESPACES) is not None
    return not (has_ended or is_superseded)
