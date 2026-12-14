import sqlite3
from collections.abc import Iterator

from src.db.connection import get_connection
from src.db.migrate import run_migrations


def get_db() -> Iterator[sqlite3.Connection]:
    connection = get_connection()
    run_migrations(connection)
    try:
        yield connection
    finally:
        connection.close()
