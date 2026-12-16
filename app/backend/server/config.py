"""Settings read from the environment: only the database path."""
import os
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent.parent


def db_path() -> str:
    """The SQLite file: APP_DB_PATH when set, else station_cards.db next to pyproject.toml."""
    return os.environ.get("APP_DB_PATH") or str(BACKEND_DIR / "station_cards.db")
