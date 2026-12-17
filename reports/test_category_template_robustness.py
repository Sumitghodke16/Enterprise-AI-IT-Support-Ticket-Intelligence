
from pathlib import Path
import re
import pandas as pd
import numpy as np

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"

FILES = {
    "train": DATA / "week2_category_train.csv",
    "validation": DATA / "week2_category_validation.csv",
    "test": DATA / "week2_category_test.csv",
}

def remove_template_noise(text):
    text = str(text).lower()

    # Remove product/platform context in parentheses
    text = re.sub(r"\([^)]*\)", " ", text)

    # Remove generic greetings and support phrases
    phrases = [
        r"\bgood morning\b",
        r"\bgood afternoon\b",
        r"\bhello\b",
        r"\bhi there\b",
        r"\bhi team\b",
        r"\bhey\b",
        r"\bquick question\b",
        r"\bneed some help here\b",
        r"\breaching out because\b",
        r"\bnot sure this is the right place\b",
        r"\bi'm having an issue\b",
        r"\bbeen struggling with this\b",
        r"\bhope you can help\b",
        r"\bhoping you can help\b",
        r"\bany help appreciated\b",
        r"\bthanks in advance\b",
        r"\bhappy to share more detail\b",
        r"\blet me know what you need from me\b",
        r"\bplease advise\b",
        r"\bthis started today\b",
        r"\bit's fairly urgent for us\b",
        r"\bwe're a bit stuck\b",
    ]

    for phrase in phrases:
        text = re.sub(phrase, " ", text)

    return re.sub(r"\s+", " ", text).strip()


datasets = {
    name: pd.read_csv(path)
    for name, path in FILES.items()
}

for name, df in datasets.items():
    df["experimental_text"] = df["clean_text"].apply(
        remove_template_noise
    )

train = datasets["train"]
validation = datasets["validation"]
test = datasets["test"]

vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    min_df=2,
    max_df=0.95,
    max_features=100000,
    sublinear_tf=True,
    dtype=np.float32
)

X_train = vectorizer.fit_transform(train["experimental_text"])
X_val = vectorizer.transform(validation["experimental_text"])
X_test = vectorizer.transform(test["experimental_text"])

model = LogisticRegression(
    max_iter=1000,
    class_weight=None
)

model.fit(X_train, train["category"])

val_predictions = model.predict(X_val)
test_predictions = model.predict(X_test)

print("\nCATEGORY TEMPLATE ROBUSTNESS EXPERIMENT")
print("=" * 60)

print("Training rows:", len(train))
print("Validation rows:", len(validation))
print("Test rows:", len(test))
print("TF-IDF features:", X_train.shape[1])

print("\nVALIDATION RESULTS")
print("Accuracy:", accuracy_score(validation["category"], val_predictions))
print("Macro-F1:", f1_score(
    validation["category"], val_predictions, average="macro"
))

print("\nTEST RESULTS")
print("Accuracy:", accuracy_score(test["category"], test_predictions))
print("Macro-F1:", f1_score(
    test["category"], test_predictions, average="macro"
))

print("\nEXPERIMENT COMPLETED")
