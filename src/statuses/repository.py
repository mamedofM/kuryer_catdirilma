import sqlite3


def add_history(
    connection: sqlite3.Connection, order_id: int, old_status: str, new_status: str
) -> None:
    # commit burada edilmir: status və tarixçə bir tranzaksiyada yazılmalıdır
    connection.execute(
        "INSERT INTO status_history (order_id, old_status, new_status) "
        "VALUES (?, ?, ?)",
        (order_id, old_status, new_status),
    )


def list_history(connection: sqlite3.Connection, order_id: int) -> list[dict]:
    rows = connection.execute(
        "SELECT old_status, new_status, changed_at "
        "FROM status_history WHERE order_id = ? ORDER BY id",
        (order_id,),
    ).fetchall()
    return [dict(row) for row in rows]
