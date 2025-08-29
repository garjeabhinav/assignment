import json
import os
from typing import List, Dict, Any
from threading import Lock
from app.core.config import settings
from datetime import date

_lock = Lock()

def _ensure_file():
    os.makedirs(os.path.dirname(settings.STORAGE_PATH), exist_ok=True)
    if not os.path.exists(settings.STORAGE_PATH):
        with open(settings.STORAGE_PATH, "w", encoding="utf-8") as f:
            json.dump({"insights": []}, f)

def _default_serializer(obj):
    if isinstance(obj, date):
        return obj.isoformat()  # convert date → "YYYY-MM-DD"
    raise TypeError(f"Object of type {obj.__class__.__name__} is not JSON serializable")

def save_insights(insights: List[Dict[str, Any]]) -> None:
    _ensure_file()
    with _lock:
        try:
            with open(settings.STORAGE_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            data = {"insights": []}
        data.setdefault("insights", []).extend(insights)
        with open(settings.STORAGE_PATH, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2, default=_default_serializer)


def load_insights() -> List[Dict[str, Any]]:
    _ensure_file()
    with _lock:
        with open(settings.STORAGE_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data.get("insights", [])
