"""Зберігання оцінок у JSON."""
import json
from pathlib import Path
from src.records import make_record

FILE = Path("records.json")


def save(records, path=FILE):
    """Замінити журнал лише після успішного запису тимчасового файла."""
    temp = path.with_suffix(".tmp")
    with temp.open("w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
    temp.replace(path)
