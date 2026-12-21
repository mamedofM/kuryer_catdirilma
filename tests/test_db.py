import sqlite3

import pytest

from src.db.connection import get_connection
from src.db.migrate import run_migrations


@pytest.fixture
def connection():
    conn = get_connection(":memory:")
    yield conn
    conn.close()


def test_migrations_create_orders_table(connection):
    run_migrations(connection)

    tables = connection.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table' AND name = 'orders'"
    ).fetchall()

    assert len(tables) == 1


def test_migrations_are_applied_only_once(connection):
    first = run_migrations(connection)
    second = run_migrations(connection)

    assert first == [
        "001_create_orders.sql",
        "002_create_couriers.sql",
        "003_create_status_history.sql",
        "004_add_courier_to_orders.sql",
    ]

    assert second == []


def test_new_order_gets_default_status(connection):
    run_migrations(connection)

    connection.execute(
        "INSERT INTO orders (address, recipient_name) VALUES (?, ?)",
        ("Nizami str. 10", "Ali Aliyev"),
    )
    row = connection.execute("SELECT status FROM orders").fetchone()

    assert row["status"] == "created"


def test_order_without_address_is_rejected(connection):
    run_migrations(connection)

    with pytest.raises(sqlite3.IntegrityError):
        connection.execute(
            "INSERT INTO orders (recipient_name) VALUES (?)", ("Ali Aliyev",)
        )
