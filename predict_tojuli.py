from pathlib import Path

import pandas as pd

from functions.predicting.build_prediction_output import build_prediction_output
from functions.predicting.load_model import load_model
from functions.predicting.predict_dwellings import predict_dwellings

PROJECT_ROOT = Path(__file__).resolve().parent
JOINED_DATASET = PROJECT_ROOT / "data" / "ep_bag_dwellings.pkl"
MODELS_DIR = PROJECT_ROOT / "models"
MODEL_NAME = "random_forest"
PREDICTIONS_CSV = PROJECT_ROOT / "data" / f"tojuli_voorspellingen_{MODEL_NAME}.csv"
HIGH_RISK_THRESHOLD = 0.5


def main():
    if not JOINED_DATASET.exists():
        raise SystemExit(f"{JOINED_DATASET.name} not found, run join_datasets.py first")
    pipeline = load_model(MODELS_DIR, MODEL_NAME)
    dwellings = pd.read_pickle(JOINED_DATASET)

    print(f"Predicting with {MODEL_NAME} for {len(dwellings):,} dwellings...")
    predictions = predict_dwellings(pipeline, dwellings, HIGH_RISK_THRESHOLD)
    prediction_output = build_prediction_output(dwellings, predictions)
    prediction_output.to_csv(PREDICTIONS_CSV, index=False)

    print(prediction_output.groupby("TOjuliBron")["Risicoklasse"].value_counts(normalize=True).round(3).to_string())
    print(f"Predictions written to {PREDICTIONS_CSV}")


if __name__ == "__main__":
    main()
