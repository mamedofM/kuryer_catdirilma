import sqlite3
from pathlib import Path

from src.db.connection import get_connection

MIGRATIONS_DIR = Path(__file__).parent / "migrations"


def run_migrations(connection: sqlite3.Connection) -> list[str]:
    connection.execute(
        "CREATE TABLE IF NOT EXISTS schema_migrations ("
        "name TEXT PRIMARY KEY, "
        "applied_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)"
    )
    applied = {
        row[0] for row in connection.execute("SELECT name FROM schema_migrations")
    }
    newly_applied = []
    for path in sorted(MIGRATIONS_DIR.glob("*.sql")):
        if path.name in applied:
            continue
        connection.executescript(path.read_text(encoding="utf-8"))
        connection.execute(
            "INSERT INTO schema_migrations (name) VALUES (?)", (path.name,)
        )
        connection.commit()
        newly_applied.append(path.name)
    return newly_applied


def main() -> None:
    connection = get_connection()
    applied = run_migrations(connection)
    connection.close()
    print(f"Applied migrations: {applied}")


if __name__ == "__main__":
    main()
