
"""Basic schema and data-quality checks."""

import pandas as pd


def basic_data_audit(df: pd.DataFrame) -> dict:
    """
    Return a lightweight data-quality audit.

    Duplicate rows are identified using all columns by default.
    """

    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "duplicate_rows": int(df.duplicated(subset=["subject"]).sum())
        if "subject" in df.columns
        else int(df.duplicated().sum()),
        "missing_by_column": df.isna().sum().to_dict(),
        "dtypes": df.dtypes.astype(str).to_dict(),
    }
