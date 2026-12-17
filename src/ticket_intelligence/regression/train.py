"""Resolution-time regression utilities.

Do not train until valid creation/resolution timestamps and prediction-time features
have been confirmed. Exclude post-resolution information to prevent leakage.
"""
from sklearn.ensemble import RandomForestRegressor

def build_baseline_regressor():
    return RandomForestRegressor(
        n_estimators=300, random_state=42, n_jobs=-1, min_samples_leaf=2
    )
