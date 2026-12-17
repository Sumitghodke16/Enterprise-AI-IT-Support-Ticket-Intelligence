"""Resolution-time inference helpers."""

def predict_duration(model, features):
    if model is None:
        raise ValueError("A trained regression model must be supplied.")
    return model.predict(features)
