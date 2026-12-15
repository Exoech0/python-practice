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


def load(path=FILE):
    """Завантажити перевірені записи або почати новий журнал."""
    try:
        with path.open(encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return []
    if not isinstance(data, list):
        raise ValueError("Очікується список оцінок.")
    records = []
    for item in data:
        if not isinstance(item, dict):
            raise ValueError("Некоректна структура запису.")
        records.append(make_record(item.get("subject"), item.get("score")))
    return records
