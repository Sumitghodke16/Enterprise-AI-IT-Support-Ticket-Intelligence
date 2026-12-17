
from pathlib import Path
import json
import joblib
import numpy as np
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    f1_score,
    classification_report
)

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
ARTIFACTS = ROOT / "artifacts" / "week2_baselines"

# Load saved model and vectorizer
model = joblib.load(
    ARTIFACTS / "priority_Logistic_Regression_Balanced.joblib"
)

vectorizer = joblib.load(
    ARTIFACTS / "priority_tfidf.joblib"
)

# Load validation and test datasets
val = pd.read_csv(DATA / "week2_priority_validation.csv")
test = pd.read_csv(DATA / "week2_priority_test.csv")

X_val = vectorizer.transform(val["clean_text"].fillna(""))
X_test = vectorizer.transform(test["clean_text"].fillna(""))

y_val = val["priority"].astype(str).to_numpy()
y_test = test["priority"].astype(str).to_numpy()

classes = model.classes_
print("Model classes:", classes)

# Obtain probabilities
val_probs = model.predict_proba(X_val)
test_probs = model.predict_proba(X_test)

# Baseline predictions
baseline_preds = classes[np.argmax(test_probs, axis=1)]

print("\nBASELINE TEST RESULTS")
print("Accuracy:", accuracy_score(y_test, baseline_preds))
print(
    "Macro-F1:",
    f1_score(y_test, baseline_preds, average="macro")
)

# Class-specific threshold adjustment.
# Select the class with the largest probability - threshold.
def predict_with_thresholds(probabilities, thresholds):
    adjusted = probabilities - thresholds

    predictions = np.argmax(adjusted, axis=1)

    # Fallback: if all adjusted scores are negative,
    # select the class with the highest original probability.
    no_positive_score = np.max(adjusted, axis=1) < 0

    predictions[no_positive_score] = np.argmax(
        probabilities[no_positive_score], axis=1
    )

    return classes[predictions]


def macro_f1_for_thresholds(thresholds):
    predictions = predict_with_thresholds(val_probs, thresholds)

    return f1_score(
        y_val,
        predictions,
        labels=classes,
        average="macro",
        zero_division=0
    )


# Coordinate search using validation data only
thresholds = np.full(len(classes), 0.25)

threshold_grid = np.arange(0.05, 0.81, 0.05)

for iteration in range(3):
    for class_index in range(len(classes)):
        best_threshold = thresholds[class_index]
        best_score = macro_f1_for_thresholds(thresholds)

        for candidate in threshold_grid:
            trial = thresholds.copy()
            trial[class_index] = candidate

            score = macro_f1_for_thresholds(trial)

            if score > best_score:
                best_score = score
                best_threshold = candidate

        thresholds[class_index] = best_threshold

    print(
        f"Iteration {iteration + 1}: "
        f"Validation Macro-F1 = "
        f"{macro_f1_for_thresholds(thresholds):.4f}"
    )

# Final validation predictions
val_tuned = predict_with_thresholds(val_probs, thresholds)

print("\nSELECTED THRESHOLDS")
for label, threshold in zip(classes, thresholds):
    print(f"{label}: {threshold:.2f}")

print("\nVALIDATION RESULTS AFTER TUNING")
print("Accuracy:", accuracy_score(y_val, val_tuned))
print(
    "Macro-F1:",
    f1_score(y_val, val_tuned, average="macro")
)

# Evaluate the tuned thresholds on test exactly once
test_tuned = predict_with_thresholds(test_probs, thresholds)

print("\nFINAL TEST RESULTS AFTER TUNING")
print("Accuracy:", accuracy_score(y_test, test_tuned))
print(
    "Macro-F1:",
    f1_score(y_test, test_tuned, average="macro")
)

print("\nPER-CLASS TEST REPORT")
print(
    classification_report(
        y_test,
        test_tuned,
        labels=classes,
        zero_division=0
    )
)

# Save results
output = {
    str(label): float(threshold)
    for label, threshold in zip(classes, thresholds)
}

with open(
    ARTIFACTS / "priority_selected_thresholds.json",
    "w",
    encoding="utf-8"
) as file:
    json.dump(output, file, indent=4)

pd.DataFrame({
    "actual": y_test,
    "baseline_prediction": baseline_preds,
    "tuned_prediction": test_tuned
}).to_csv(
    ARTIFACTS / "priority_threshold_predictions.csv",
    index=False
)

print("\nThresholds and predictions saved successfully.")
