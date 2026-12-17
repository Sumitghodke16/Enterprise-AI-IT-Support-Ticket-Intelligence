import pandas as pd
from src.ticket_intelligence.data.validate import basic_data_audit

def test_basic_data_audit():
    df = pd.DataFrame({"subject": ["a", "a"], "priority": ["high", None]})
    result = basic_data_audit(df)
    assert result["rows"] == 2
    assert result["duplicate_rows"] == 1
    assert result["missing_by_column"]["priority"] == 1
