import pandas as pd

from labia.analysis import describe_data, iqr_outlier_mask
from labia.demo import make_demo


def test_iqr_warning_is_explicit_baseline():
    df = pd.DataFrame({"signal": [1, 2, 2, 3, 3, 4, 4, 100]})
    result = describe_data(df)
    assert result["rows"] == 8
    assert result["alerts"]
    assert "pas IA" in result["alerts"][0]["Méthode"]


def test_empty_numeric_features():
    result = describe_data(pd.DataFrame({"lot": ["A", "B"]}))
    assert result["numeric_columns"] == []


def test_demo_anomaly_is_signalled():
    result = describe_data(make_demo())
    assert result["rows"] == 61
    assert result["alerts"]
    assert {"pH", "temperature_C"} & {alert["Variable"] for alert in result["alerts"]}


def test_constant_measure_not_anomaly():
    flags = iqr_outlier_mask(pd.Series([7.0] * 12))
    assert not flags.any()


def test_missing_values():
    result = describe_data(pd.DataFrame({"mesure": [1.0, None, 2.0]}))
    assert result["missing"] == 1
