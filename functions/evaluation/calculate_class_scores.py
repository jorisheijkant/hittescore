from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score

from variables.dataset import RISK_CLASS_LABELS


def calculate_class_scores(true_classes, predicted_classes) -> dict:
    per_class_scores = {
        "precision": precision_score(true_classes, predicted_classes, labels=RISK_CLASS_LABELS, average=None, zero_division=0),
        "recall": recall_score(true_classes, predicted_classes, labels=RISK_CLASS_LABELS, average=None, zero_division=0),
    }
    return {
        "class_accuracy": accuracy_score(true_classes, predicted_classes),
        "class_macro_F1": f1_score(true_classes, predicted_classes, average="macro"),
        **{
            f"{metric}_{label}": scores[index]
            for index, label in enumerate(RISK_CLASS_LABELS)
            for metric, scores in per_class_scores.items()
        },
    }
