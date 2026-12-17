
from pathlib import Path
import pandas as pd
import re
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.feature_selection import chi2

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "processed"

FILES = {
    "train": DATA_DIR / "week2_category_train.csv",
    "validation": DATA_DIR / "week2_category_validation.csv",
    "test": DATA_DIR / "week2_category_test.csv",
}

TARGET = "category"
TEXT = "clean_text"

# 1. Load datasets
data = {
    name: pd.read_csv(path)
    for name, path in FILES.items()
}

for name, df in data.items():
    print(f"\n{name.upper()}: {df.shape}")
    print("Columns:", df.columns.tolist())

    if TARGET not in df.columns or TEXT not in df.columns:
        raise ValueError(f"{name} is missing {TARGET} or {TEXT}")

train = data["train"]
validation = data["validation"]
test = data["test"]

# 2. Check class distributions
print("\n" + "=" * 70)
print("CATEGORY DISTRIBUTION")
print("=" * 70)

for name, df in data.items():
    print(f"\n{name.upper()}")
    print(df[TARGET].value_counts().to_string())

# 3. Check exact text overlap between splits
print("\n" + "=" * 70)
print("EXACT TEXT OVERLAP")
print("=" * 70)

train_texts = set(train[TEXT].fillna("").astype(str))
validation_texts = set(validation[TEXT].fillna("").astype(str))
test_texts = set(test[TEXT].fillna("").astype(str))

print("Train ∩ Validation:", len(train_texts & validation_texts))
print("Train ∩ Test:", len(train_texts & test_texts))
print("Validation ∩ Test:", len(validation_texts & test_texts))

# 4. Check whether category names appear directly in descriptions
print("\n" + "=" * 70)
print("CATEGORY NAME IN TEXT CHECK")
print("=" * 70)

for category in sorted(train[TARGET].dropna().unique()):
    category_text = str(category).lower()
    pattern = r"\b" + re.escape(category_text) + r"\b"

    train_match = train[TEXT].fillna("").str.lower().str.contains(
        pattern, regex=True
    ).mean()

    test_match = test[TEXT].fillna("").str.lower().str.contains(
        pattern, regex=True
    ).mean()

    print(
        f"{category}: "
        f"train={train_match:.2%}, "
        f"test={test_match:.2%}"
    )

# 5. Find the most informative words for each category
print("\n" + "=" * 70)
print("TOP WORDS ASSOCIATED WITH EACH CATEGORY")
print("=" * 70)

vectorizer = CountVectorizer(
    stop_words="english",
    min_df=5,
    max_features=20000
)

X = vectorizer.fit_transform(train[TEXT].fillna("").astype(str))
y = train[TARGET].astype(str)

feature_names = vectorizer.get_feature_names_out()

scores, p_values = chi2(X, y)

for class_index, category in enumerate(vectorizer.classes_ if hasattr(vectorizer, "classes_") else sorted(y.unique())):
    print(f"\n{category}:")

    class_mask = (y == category).astype(int)

    class_scores, _ = chi2(X, class_mask)

    top_indices = class_scores.argsort()[-15:][::-1]

    print(", ".join(feature_names[i] for i in top_indices))
# 6. Display sample ticket descriptions by category
print("\n" + "=" * 70)
print("SAMPLE TEST TICKETS")
print("=" * 70)

for category in sorted(test[TARGET].dropna().unique()):
    print(f"\nCATEGORY: {category}")

    samples = test.loc[
        test[TARGET] == category, TEXT
    ].dropna().head(3)

    for i, sample in enumerate(samples, start=1):
        print(f"{i}. {sample[:400]}")

print("\nDIAGNOSTIC COMPLETED")
