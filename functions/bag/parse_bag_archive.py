import os
import zipfile
from functools import partial
from itertools import chain
from multiprocessing import Pool

import pandas as pd

from classes.bag_table import BagTable
from functions.bag.parse_bag_member import parse_bag_member


def parse_bag_archive(table: BagTable) -> pd.DataFrame:
    with zipfile.ZipFile(table.archive_path) as archive:
        member_names = [name for name in archive.namelist() if name.endswith(".xml")]

    print(f"Parsing {len(member_names):,} files from {table.archive_path.name}...")
    parsed_members = []
    with Pool(os.cpu_count()) as pool:
        for parsed_member in pool.imap_unordered(partial(parse_bag_member, table=table), member_names, chunksize=4):
            parsed_members.append(parsed_member)
            if len(parsed_members) % 250 == 0:
                print(f"  {len(parsed_members):,}/{len(member_names):,} files", flush=True)
    return pd.DataFrame(chain.from_iterable(parsed_members))
