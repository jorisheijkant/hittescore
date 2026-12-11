from dataclasses import dataclass

from sklearn.base import BaseEstimator, is_classifier


@dataclass(frozen=True)
class ModelSpec:
    name: str
    estimator: BaseEstimator

    @property
    def is_classifier(self) -> bool:
        return is_classifier(self.estimator)
