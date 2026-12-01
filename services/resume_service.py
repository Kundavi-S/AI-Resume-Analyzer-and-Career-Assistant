import json
from datetime import datetime, timezone
from pathlib import Path

from config import STORAGE_DIR

HISTORY_FILE = STORAGE_DIR / "analysis_history.json"


def save_analysis(task, result):
    if HISTORY_FILE.exists():
        try:
            history = json.loads(
                HISTORY_FILE.read_text(encoding="utf-8")
            )
        except json.JSONDecodeError:
            history = []
    else:
        history = []

    history.append({
        "task": task,
        "result": result,
        "created_at": datetime.now(timezone.utc).isoformat()
    })

    HISTORY_FILE.write_text(
        json.dumps(history, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )


def get_analysis_history():
    if not HISTORY_FILE.exists():
        return []

    try:
        return json.loads(
            HISTORY_FILE.read_text(encoding="utf-8")
        )
    except json.JSONDecodeError:
        return []