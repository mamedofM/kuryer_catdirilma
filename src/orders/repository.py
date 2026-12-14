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


def list_orders(
    connection: sqlite3.Connection, status: str | None = None
) -> list[dict]:
    if status is None:
        rows = connection.execute(
            "SELECT id, address, recipient_name, status, created_at "
            "FROM orders ORDER BY id"
        ).fetchall()
    else:
        rows = connection.execute(
            "SELECT id, address, recipient_name, status, created_at "
            "FROM orders WHERE status = ? ORDER BY id",
            (status,),
        ).fetchall()
    return [dict(row) for row in rows]


def update_status(
    connection: sqlite3.Connection, order_id: int, old_status: str, new_status: str
) -> bool:
    # commit çağıran tərəfdədir (statuses modulu)
    cursor = connection.execute(
        "UPDATE orders SET status = ? WHERE id = ? AND status = ?",
        (new_status, order_id, old_status),
    )
    return cursor.rowcount == 1
