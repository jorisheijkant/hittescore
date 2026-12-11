import zipfile

from lxml import etree

from classes.bag_table import BagTable


def parse_bag_member(member_name: str, table: BagTable) -> list[dict]:
    parsed_records = []
    with zipfile.ZipFile(table.archive_path) as archive, archive.open(member_name) as member:
        for _, record in etree.iterparse(member, events=("end",), tag=table.record_tag):
            parsed_record = table.record_parser(record)
            if parsed_record:
                parsed_records.append(parsed_record)
            record.clear()
    return parsed_records
