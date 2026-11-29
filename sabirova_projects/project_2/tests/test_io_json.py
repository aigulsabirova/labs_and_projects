import json
import pytest
from num_series.io_json import save_series_json, load_series_json

def test_json_roundtrip(tmp_path):
    file_path = tmp_path / "subdir" / "series.json"
    original = [1.0, 2.5, -3.75, 4.0]
    save_series_json(original, file_path, meta={"kind": "sine"})

    assert file_path.exists()
    loaded, meta = load_series_json(file_path, with_meta=True)
    assert loaded == pytest.approx(original)
    assert meta["kind"] == "sine"
    assert meta["n"] == 4

def test_json_errors(tmp_path):
    with pytest.raises(ValueError):
        save_series_json([], tmp_path / "empty.json")
    with pytest.raises(ValueError):
        load_series_json(tmp_path / "no_file.json")