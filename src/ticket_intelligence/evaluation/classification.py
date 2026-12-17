"""Classification evaluation."""
from sklearn.metrics import classification_report, confusion_matrix

def evaluate_classifier(y_true, y_pred) -> dict:
    return {
        "classification_report": classification_report(
            y_true, y_pred, output_dict=True, zero_division=0
        ),
        "confusion_matrix": confusion_matrix(y_true, y_pred).tolist(),
    }
