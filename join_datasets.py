import argparse
from pathlib import Path

from classes.bag_table import BagTable
from functions.bag.load_bag_table import load_bag_table
from functions.bag.parse_pand import parse_pand
from functions.bag.parse_verblijfsobject import parse_verblijfsobject
from functions.data.add_postcode_region import add_postcode_region
from functions.data.keep_latest_label_per_dwelling import keep_latest_label_per_dwelling
from functions.data.load_residential_labels import load_residential_labels
from functions.bag3d.load_3dbag_features import load_3dbag_features
from functions.facades.load_facade_exposure import load_facade_exposure
from functions.join.attach_pand_features import attach_pand_features
from functions.join.join_labels_with_bag import join_labels_with_bag
from functions.join.log_feature_coverage import log_feature_coverage
from variables.bag import PAND_TAG, VERBLIJFSOBJECT_TAG

PROJECT_ROOT = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"
BAG_DIR = DATA_DIR / "lvbag-extract-nl"
ENERGY_LABELS_CSV = DATA_DIR / "energielabels.csv"
ENERGY_LABELS_CACHE = DATA_DIR / "energy_labels_residential.pkl"
VERBLIJFSOBJECTEN = BagTable(
    archive_path=BAG_DIR / "9999VBO08112026.zip",
    cache_path=DATA_DIR / "bag_verblijfsobjecten.pkl",
    record_tag=VERBLIJFSOBJECT_TAG,
    record_parser=parse_verblijfsobject,
)
PANDEN = BagTable(
    archive_path=BAG_DIR / "9999PND08112026.zip",
    cache_path=DATA_DIR / "bag_panden.pkl",
    record_tag=PAND_TAG,
    record_parser=parse_pand,
)
FACADE_EXPOSURE_CACHE = DATA_DIR / "bag_gevels.pkl"
BAG3D_GEOPACKAGE = DATA_DIR / "3dbag_nl.gpkg"
BAG3D_FEATURES_CACHE = DATA_DIR / "3dbag_panden.pkl"
JOINED_DATASET = DATA_DIR / "ep_bag_dwellings.pkl"


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Join EP-online energy labels with BAG buildings.")
    parser.add_argument("--refresh-cache", action="store_true", help="re-read the CSV and BAG archives")
    return parser.parse_args()


def main():
    arguments = parse_arguments()
    residential_labels = load_residential_labels(ENERGY_LABELS_CSV, ENERGY_LABELS_CACHE, arguments.refresh_cache)
    unique_labels = add_postcode_region(keep_latest_label_per_dwelling(residential_labels))
    verblijfsobjecten = load_bag_table(VERBLIJFSOBJECTEN, arguments.refresh_cache)
    panden = load_bag_table(PANDEN, arguments.refresh_cache)
    facade_exposure = load_facade_exposure(panden, FACADE_EXPOSURE_CACHE, arguments.refresh_cache)
    bag3d_features = load_3dbag_features(BAG3D_GEOPACKAGE, BAG3D_FEATURES_CACHE, arguments.refresh_cache)
    panden_with_features = attach_pand_features(panden, [facade_exposure, bag3d_features])

    dwellings = join_labels_with_bag(unique_labels, verblijfsobjecten, panden_with_features)
    dwellings.to_pickle(JOINED_DATASET)
    log_feature_coverage(dwellings)
    print(f"Joined dataset written to {JOINED_DATASET}")


if __name__ == "__main__":
    main()
