import sqlite3

DB_PATH = "courier.db"


def get_connection(db_path: str = DB_PATH) -> sqlite3.Connection:
    connection = sqlite3.connect(db_path, check_same_thread=False)
    connection.row_factory = sqlite3.Row
    return connection
