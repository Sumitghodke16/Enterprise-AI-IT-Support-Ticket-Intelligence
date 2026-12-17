"""Inference helpers for trained classification pipelines."""

def predict_one(model, text: str):
    if model is None:
        raise ValueError("A trained model must be supplied.")
    return model.predict([text])[0]
