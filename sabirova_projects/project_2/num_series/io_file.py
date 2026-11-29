import re
from pathlib import Path
from typing import List, Union

PathLike = Union[str, Path]
_SEPARATORS = re.compile(r"[;,\s]+")

def load_series_txt(path: PathLike) -> List[float]:
    file_path = Path(path)
    if not file_path.exists():
        raise ValueError(f"Файл не найден: {file_path}")
    result = []
    with file_path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                result.append(float(line))
    return result

def load_series_csv(path: PathLike) -> List[float]:
    file_path = Path(path)
    if not file_path.exists():
        raise ValueError(f"Файл не найден: {file_path}")
    result = []
    with file_path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            tokens = [t for t in _SEPARATORS.split(line) if t]
            try:
                result.extend([float(t) for t in tokens])
            except ValueError:
                continue
    return result

def load_series_auto(path: PathLike) -> List[float]:
    from .io_json import load_series_json
    suffix = Path(path).suffix.lower()
    if suffix == ".json":
        return load_series_json(path)
    if suffix in {".txt", ".dat"}:
        return load_series_txt(path)
    return load_series_csv(path)