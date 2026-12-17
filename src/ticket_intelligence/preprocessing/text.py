"""Minimal text normalization; adapt only after inspecting the dataset."""
import re
import pandas as pd

def normalize_text(value) -> str:
    if pd.isna(value):
        return ""
    text = str(value).lower()
    text = re.sub(r"\\s+", " ", text).strip()
    return text
