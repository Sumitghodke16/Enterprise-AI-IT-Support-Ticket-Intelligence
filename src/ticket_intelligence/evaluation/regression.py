"""Regression evaluation."""
from sklearn.metrics import mean_absolute_error, median_absolute_error

def evaluate_regressor(y_true, y_pred) -> dict:
    return {
        "mae": float(mean_absolute_error(y_true, y_pred)),
        "median_absolute_error": float(median_absolute_error(y_true, y_pred)),
    }
