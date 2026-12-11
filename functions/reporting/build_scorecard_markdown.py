import pandas as pd

from classes.dataset_split import DatasetSplit
from functions.reporting.format_markdown_table import format_markdown_table
from functions.reporting.format_scorecard_values import format_scorecard_values
from variables.dataset import ALL_FEATURES, TARGET_COLUMN


def build_scorecard_markdown(scorecard: pd.DataFrame, split: DatasetSplit) -> str:
    return "\n".join([
        "# TOjuli model scorecard",
        "",
        f"- Target: `{TARGET_COLUMN}`",
        f"- Features: {', '.join(ALL_FEATURES)}",
        f"- Train rows: {len(split.train_features):,}, test rows: {len(split.test_features):,}",
        f"- Test set TOjuli: mean {split.test_target.mean():.2f}, median {split.test_target.median():.2f}",
        "",
        format_markdown_table(format_scorecard_values(scorecard)),
        "",
    ])
