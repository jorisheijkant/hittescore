import pandas as pd

from variables.bag3d import PAND_ID_PREFIX


def strip_pand_prefix(identifiers: pd.Series) -> pd.Series:
    return identifiers.str.removeprefix(PAND_ID_PREFIX)
