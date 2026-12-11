import argparse
from pathlib import Path

import pandas as pd

from functions.data.clean_labelled_data import clean_labelled_data
from functions.data.sample_dwellings import sample_dwellings
from functions.data.split_dataset import split_dataset
from functions.evaluation.train_all_models import train_all_models
from functions.models.build_model_catalog import build_model_catalog
from functions.reporting.write_feature_importance import write_feature_importance
from functions.reporting.write_scorecard import write_scorecard

PROJECT_ROOT = Path(__file__).resolve().parent
JOINED_DATASET = PROJECT_ROOT / "data" / "ep_bag_dwellings.pkl"
MODELS_DIR = PROJECT_ROOT / "models"
SAMPLE_SIZE = 500_000
TEST_FRACTION = 0.2
RANDOM_STATE = 42


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Train and compare TOjuli prediction models.")
    parser.add_argument("--sample", type=int, default=SAMPLE_SIZE, help="number of dwellings to use, 0 for all")
    parser.add_argument("--only", nargs="*", help="only train the models with these names")
    return parser.parse_args()


def main():
    arguments = parse_arguments()
    if not JOINED_DATASET.exists():
        raise SystemExit(f"{JOINED_DATASET.name} not found, run join_datasets.py first")
    MODELS_DIR.mkdir(exist_ok=True)

    all_dwellings = pd.read_pickle(JOINED_DATASET)
    dwellings = sample_dwellings(clean_labelled_data(all_dwellings), arguments.sample, RANDOM_STATE)
    split = split_dataset(dwellings, TEST_FRACTION, RANDOM_STATE)

    model_specs = build_model_catalog(RANDOM_STATE)
    if arguments.only:
        model_specs = [spec for spec in model_specs if spec.name in arguments.only]

    all_scores, all_importances = train_all_models(model_specs, split, MODELS_DIR)
    write_scorecard(all_scores, split, MODELS_DIR)
    write_feature_importance(all_importances, MODELS_DIR)


if __name__ == "__main__":
    main()
