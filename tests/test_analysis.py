import pandas as pd

from labia.analysis import describe_data


def test_iqr_warning_is_explicit_baseline():
    df = pd.DataFrame({"signal": [1, 2, 2, 3, 3, 4, 4, 100]})
    result = describe_data(df)
    assert result["rows"] == 8
    assert result["alerts"]
    assert "pas une IA" in result["alerts"][0]["methode"]


def test_empty_numeric_features():
    result = describe_data(pd.DataFrame({"lot": ["A", "B"]}))
    assert result["numeric_columns"] == []
