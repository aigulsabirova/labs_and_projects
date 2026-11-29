import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

PathLike = Union[str, Path]

def save_series_json(data: List[float], path: PathLike, meta: Optional[Dict[str, Any]] = None, indent: int = 2) -> None:
    if not data:
        raise ValueError("Ряд пуст: нечего сохранять")
    payload = {
        "meta": {"n": len(data), "created": datetime.now().isoformat(timespec="seconds"), **(meta or {})},
        "data": list(data),
    }
    file_path = Path(path)
    try:
        file_path.parent.mkdir(parents=True, exist_ok=True)
        with file_path.open("w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=indent)
    except OSError as err:
        raise ValueError(f"Не удалось записать файл {file_path}: {err}") from err

def load_series_json(path: PathLike, with_meta: bool = False):
    file_path = Path(path)
    if not file_path.exists():
        raise ValueError(f"Файл не найден: {file_path}")
    try:
        with file_path.open("r", encoding="utf-8") as f:
            payload = json.load(f)
    except Exception as err:
        raise ValueError(f"Ошибка чтения JSON {file_path}: {err}") from err

    if isinstance(payload, list):
        data, meta = payload, {}
    elif isinstance(payload, dict) and "data" in payload:
        data, meta = payload["data"], payload.get("meta", {})
    else:
        raise ValueError("Некорректная структура JSON")

    result = [float(v) for v in data]
    return (result, meta) if with_meta else result