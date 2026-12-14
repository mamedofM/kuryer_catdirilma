import sqlite3


def create_order(
    connection: sqlite3.Connection, address: str, recipient_name: str
) -> dict:
    cursor = connection.execute(
        "INSERT INTO orders (address, recipient_name) VALUES (?, ?)",
        (address, recipient_name),
    )
    connection.commit()
    return get_order(connection, cursor.lastrowid)


def get_order(connection: sqlite3.Connection, order_id: int) -> dict | None:
    row = connection.execute(
        "SELECT id, address, recipient_name, status, created_at "
        "FROM orders WHERE id = ?",
        (order_id,),
    ).fetchone()
    return dict(row) if row else None
