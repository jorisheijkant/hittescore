import pandas as pd

from classes.bag_table import BagTable
from functions.bag.parse_bag_archive import parse_bag_archive


def load_bag_table(table: BagTable, should_refresh_cache: bool) -> pd.DataFrame:
    if table.cache_path.exists() and not should_refresh_cache:
        print(f"Loading cached BAG data from {table.cache_path.name}")
        return pd.read_pickle(table.cache_path)

    bag_records = parse_bag_archive(table)
    bag_records.to_pickle(table.cache_path)
    return bag_records
