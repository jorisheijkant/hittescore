from pathlib import Path

import pandas as pd

from classes.dataset_split import DatasetSplit
from functions.reporting.build_scorecard_markdown import build_scorecard_markdown


def write_scorecard(all_scores: list[dict], split: DatasetSplit, models_dir: Path) -> pd.DataFrame:
    scorecard = pd.DataFrame(all_scores)
    scorecard.to_csv(models_dir / "scorecard.csv", index=False)
    (models_dir / "scorecard.md").write_text(build_scorecard_markdown(scorecard, split))
    print(f"Scorecard written to {models_dir / 'scorecard.md'}")
    return scorecard
