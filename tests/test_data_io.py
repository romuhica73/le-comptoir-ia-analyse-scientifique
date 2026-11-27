from io import BytesIO

import pandas as pd
import pytest

from labia.data_io import SOURCE_COLUMN, combine_files, detect_numeric_columns, load_file


def test_import_csv_semicolon():
    df = load_file("essai.csv", b"temps_h;ph\n0;7\n1;8\n")
    assert df.shape == (2, 2)
    assert "ph" in detect_numeric_columns(df)


def test_import_french_decimal_csv():
    df = load_file("fr.csv", "temps_h;pH\n0;7,1\n2;7,2\n".encode())
    assert pd.api.types.is_numeric_dtype(df["pH"])
    assert float(df["pH"].iloc[1]) == pytest.approx(7.2)


def test_import_excel():
    stream = BytesIO()
    pd.DataFrame({"temps_h": [0, 2], "pH": [7.0, 6.9]}).to_excel(stream, index=False)
    df = load_file("test.xlsx", stream.getvalue())
    assert df.shape == (2, 2)


def test_multiple_sources():
    raw = b"temps_h,ph\n0,7\n1,8\n"
    df = combine_files([("a.csv", raw), ("b.csv", raw)])
    assert len(df) == 4
    assert set(df[SOURCE_COLUMN]) == {"a.csv", "b.csv"}


def test_unsupported_format():
    with pytest.raises(ValueError, match="Format non pris"):
        load_file("unsafe.xlsm", b"test")


def test_reserved_column_is_rejected():
    with pytest.raises(ValueError, match="réservée"):
        combine_files([("sample.csv", b"fichier_source,value\nfoo,1\n")])
