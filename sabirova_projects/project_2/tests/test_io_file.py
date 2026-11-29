import pytest
from num_series.io_file import load_series_txt, load_series_csv

def test_txt_loading(tmp_path):
    p = tmp_path / "data.txt"
    p.write_text("# коммент\n\n1.5\n2.0\n3.25\n\n", encoding="utf-8")
    assert load_series_txt(p) == [1.5, 2.0, 3.25]

def test_csv_loading(tmp_path):
    p = tmp_path / "data.csv"
    p.write_text("value\n1.0, 2.5\n3.0; 4.5\n", encoding="utf-8")
    assert load_series_csv(p) == [1.0, 2.5, 3.0, 4.5]

def test_file_errors(tmp_path):
    with pytest.raises(ValueError):
        load_series_txt(tmp_path / "no.txt")