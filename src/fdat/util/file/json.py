import json
from datetime import datetime
from pathlib import Path


def ensure_file(filepath: Path) -> None:

    if not filepath.exists():
        filepath.write_text("{}", encoding="utf-8")


def _load(filepath: Path) -> dict[str, str]:
    ensure_file(filepath)

    with filepath.open("r", encoding="utf-8") as f:
        return json.load(f)


def _save(filepath: Path,
          data: dict[str, str]) -> None:

    with filepath.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, sort_keys=True)


def get_last_updated(filepath: Path,
                     model: str) -> datetime | None:

    value = _load(filepath).get(model)
    return datetime.fromisoformat(value) if value else None


def set_last_updated(filepath: Path,
                     model: str,
                     timestamp: datetime) -> None:

    data = _load(filepath)
    data[model] = timestamp.isoformat()
    _save(filepath, data)
