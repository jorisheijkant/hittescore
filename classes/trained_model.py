from dataclasses import dataclass

from sklearn.pipeline import Pipeline

from classes.model_spec import ModelSpec


@dataclass(frozen=True)
class TrainedModel:
    spec: ModelSpec
    pipeline: Pipeline
