from pathlib import Path

import pandas as pd

from functions.reporting.build_importance_markdown import build_importance_markdown


def write_feature_importance(all_importances: list[pd.DataFrame], models_dir: Path) -> None:
    if not all_importances:
        return
    importances = pd.concat(all_importances, ignore_index=True)
    importances.to_csv(models_dir / "feature_importance.csv", index=False)
    (models_dir / "feature_importance.md").write_text(build_importance_markdown(importances))
    print(f"Feature importance written to {models_dir / 'feature_importance.md'}")
