import time

from sklearn.base import clone
from sklearn.pipeline import Pipeline

from classes.dataset_split import DatasetSplit
from classes.model_spec import ModelSpec
from functions.evaluation.calculate_class_scores import calculate_class_scores
from functions.evaluation.calculate_regression_scores import calculate_regression_scores
from functions.evaluation.to_risk_class import to_risk_class
from functions.models.build_preprocessor import build_preprocessor


def evaluate_model(spec: ModelSpec, split: DatasetSplit) -> tuple[Pipeline, dict]:
    pipeline = Pipeline([
        ("preprocess", build_preprocessor()),
        ("model", clone(spec.estimator)),
    ])
    training_target = to_risk_class(split.train_target) if spec.is_classifier else split.train_target

    fit_start = time.perf_counter()
    pipeline.fit(split.train_features, training_target)
    fit_seconds = time.perf_counter() - fit_start

    predict_start = time.perf_counter()
    predictions = pipeline.predict(split.test_features)
    predict_seconds = time.perf_counter() - predict_start

    if spec.is_classifier:
        scores = calculate_class_scores(to_risk_class(split.test_target), predictions)
    else:
        scores = calculate_regression_scores(split.test_target, predictions)

    return pipeline, {
        "model": spec.name,
        **scores,
        "train_rows": len(split.train_features),
        "fit_seconds": fit_seconds,
        "predict_seconds": predict_seconds,
    }
