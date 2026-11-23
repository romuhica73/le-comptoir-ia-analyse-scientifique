from labia.data_io import combine_files, detect_numeric_columns, load_file


def test_import_csv_semicolon():
    df = load_file("essai.csv", b"temps_h;ph\n0;7\n1;8\n")
    assert df.shape == (2, 2)
    assert "ph" in detect_numeric_columns(df)


def test_multiple_sources():
    raw = b"temps_h,ph\n0,7\n1,8\n"
    df = combine_files([("a.csv", raw), ("b.csv", raw)])
    assert len(df) == 4
    assert set(df["fichier_source"]) == {"a.csv", "b.csv"}
