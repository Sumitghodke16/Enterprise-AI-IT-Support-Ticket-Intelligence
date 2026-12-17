"""Baseline text-classification training utilities."""
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

def build_tfidf_logistic_regression():
    """Return an unfitted baseline pipeline; fit only after defining a valid split."""
    return Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_features=100_000)),
        ("classifier", LogisticRegression(max_iter=1000, class_weight="balanced")),
    ])
