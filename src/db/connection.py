import os
import sqlite3
from pathlib import Path

DEFAULT_DB_PATH = Path("data/kuryer.db")


def get_db_path() -> Path:
    env_path = os.getenv("DATABASE_PATH") or os.getenv("DB_PATH")
    return Path(env_path) if env_path else DEFAULT_DB_PATH


def get_connection(db_path: str | Path | None = None) -> sqlite3.Connection:
    target = Path(db_path) if db_path is not None else get_db_path()
    if str(target) != ":memory:":
        target.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(target, check_same_thread=False)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON;")
    return connection
