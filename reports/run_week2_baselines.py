
from pathlib import Path
import json
import time
import warnings

import joblib
import numpy as np
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import ComplementNB
from sklearn.svm import LinearSVC

from sklearn.metrics import (
    accuracy_score,
    f1_score,
    precision_recall_fscore_support,
    classification_report,
    confusion_matrix
)

warnings.filterwarnings("ignore")

ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = ROOT / "data" / "processed"
REPORT_DIR = ROOT / "reports"
ARTIFACT_DIR = ROOT / "artifacts" / "week2_baselines"

ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)

TARGETS = ["category", "priority", "assigned_team"]

# Set to None to use the full training datasets.
# Start with 50,000 for a faster first experiment.
TRAIN_SAMPLE_SIZE = 50_000

MAX_FEATURES = 100_000

metrics = []
error_examples = []

def load_data(target):
    prefix = f"week2_{target}"

    train = pd.read_csv(DATA_DIR / f"{prefix}_train.csv")
    validation = pd.read_csv(
        DATA_DIR / f"{prefix}_validation.csv"
    )
    test = pd.read_csv(DATA_DIR / f"{prefix}_test.csv")

    return train, validation, test


def build_vectorizer():
    return TfidfVectorizer(
        ngram_range=(1, 2),
        min_df=2,
        max_df=0.95,
        max_features=MAX_FEATURES,
        sublinear_tf=True,
        strip_accents="unicode",
        dtype=np.float32
    )


def evaluate_model(
    target,
    model_name,
    model,
    X_train,
    y_train,
    X_val,
    y_val,
    X_test,
    y_test,
    save_prefix
):
    print(f"\nTraining {target} - {model_name}")

    start = time.time()
    model.fit(X_train, y_train)
    train_seconds = time.time() - start

    val_pred = model.predict(X_val)
    test_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, test_pred)
    macro_f1 = f1_score(
        y_test, test_pred,
        average="macro",
        zero_division=0
    )

    weighted_f1 = f1_score(
        y_test, test_pred,
        average="weighted",
        zero_division=0
    )

    metrics.append({
        "target": target,
        "model": model_name,
        "validation_macro_f1": f1_score(
            y_val, val_pred,
            average="macro",
            zero_division=0
        ),
        "test_accuracy": accuracy,
        "test_macro_f1": macro_f1,
        "test_weighted_f1": weighted_f1,
        "training_seconds": round(train_seconds, 2),
        "test_rows": len(y_test)
    })

    report = pd.DataFrame(
        classification_report(
            y_test,
            test_pred,
            output_dict=True,
            zero_division=0
        )
    ).T

    report.to_csv(
        ARTIFACT_DIR / f"{save_prefix}_per_class_metrics.csv"
    )

    labels = np.unique(
        np.concatenate([
            np.asarray(y_test),
            np.asarray(test_pred)
        ])
    )

    cm = confusion_matrix(
        y_test,
        test_pred,
        labels=labels
    )

    pd.DataFrame(
        cm,
        index=labels,
        columns=labels
    ).to_csv(
        ARTIFACT_DIR / f"{save_prefix}_confusion_matrix.csv"
    )

    misclassified = np.asarray(y_test) != test_pred
    positions = np.flatnonzero(misclassified)

    for pos in positions[:500]:
        error_examples.append({
            "target": target,
            "model": model_name,
            "text": X_test[pos],
            "actual": y_test.iloc[pos],
            "predicted": test_pred[pos]
        })

    print("Validation Macro-F1:",
          round(metrics[-1]["validation_macro_f1"], 4))
    print("Test Macro-F1:", round(macro_f1, 4))
    print("Test accuracy:", round(accuracy, 4))
    print("Training seconds:", round(train_seconds, 2))

    return model


for target in TARGETS:

    print("\n" + "=" * 70)
    print("TARGET:", target)

    train, validation, test = load_data(target)

    # Reproducible sample for the first run.
    if (
        TRAIN_SAMPLE_SIZE is not None
        and len(train) > TRAIN_SAMPLE_SIZE
    ):
        train = train.sample(
            n=TRAIN_SAMPLE_SIZE,
            random_state=42
        )

    X_train = train["clean_text"].fillna("").astype(str)
    y_train = train[target]

    X_val = validation["clean_text"].fillna("").astype(str)
    y_val = validation[target]

    X_test = test["clean_text"].fillna("").astype(str)
    y_test = test[target]

    print("Training rows:", len(train))
    print("Validation rows:", len(validation))
    print("Test rows:", len(test))
    print("Training classes:", y_train.nunique())
    print("Test classes:", y_test.nunique())

    # Fit TF-IDF only on training text.
    vectorizer = build_vectorizer()

    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_val_tfidf = vectorizer.transform(X_val)
    X_test_tfidf = vectorizer.transform(X_test)

    print("TF-IDF training shape:", X_train_tfidf.shape)

    joblib.dump(
        vectorizer,
        ARTIFACT_DIR / f"{target}_tfidf.joblib"
    )

    # Models
    models = {
        "Dummy_Most_Frequent": DummyClassifier(
            strategy="most_frequent"
        ),

        "Logistic_Regression": LogisticRegression(
            max_iter=1000,
            class_weight=None,
            solver="lbfgs"
        ),

        "Logistic_Regression_Balanced": LogisticRegression(
            max_iter=1000,
            class_weight="balanced",
            solver="lbfgs"
        ),

        "Complement_Naive_Bayes": ComplementNB(
            alpha=0.5
        ),

        "Linear_SVM": LinearSVC(
            class_weight=None,
            max_iter=3000
        )
    }

    for model_name, estimator in models.items():

        # Naive Bayes requires non-negative features,
        # which TF-IDF provides.
        model = estimator

        model = evaluate_model(
            target,
            model_name,
            model,
            X_train_tfidf,
            y_train,
            X_val_tfidf,
            y_val,
            X_test_tfidf,
            y_test,
            f"{target}_{model_name}"
        )

        # Save trained model.
        joblib.dump(
            model,
            ARTIFACT_DIR / f"{target}_{model_name}.joblib"
        )

    print(f"\nCompleted target: {target}")


# Save aggregate metrics.
metrics_df = pd.DataFrame(metrics)

metrics_df.to_csv(
    REPORT_DIR / "week2_model_comparison.csv",
    index=False
)

# Save error examples.
errors_df = pd.DataFrame(error_examples)

errors_df.to_csv(
    ARTIFACT_DIR / "misclassified_examples.csv",
    index=False
)

print("\n" + "=" * 70)
print("ALL BASELINE EXPERIMENTS COMPLETED")
print(metrics_df.to_string(index=False))

print("\nMetrics saved:", REPORT_DIR / "week2_model_comparison.csv")
print("Artifacts saved:", ARTIFACT_DIR)
