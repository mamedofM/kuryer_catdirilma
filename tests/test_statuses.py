import pytest
from fastapi.testclient import TestClient

from src.db.connection import get_connection
from src.db.dependencies import get_db
from src.db.migrate import run_migrations
from src.main import app
from src.statuses import repository
from src.statuses.transitions import OrderStatus


@pytest.fixture
def connection():
    conn = get_connection(":memory:")
    run_migrations(conn)
    yield conn
    conn.close()


@pytest.fixture
def client(connection):
    def override_get_db():
        yield connection

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()


def make_order(connection, status):
    cursor = connection.execute(
        "INSERT INTO orders (address, recipient_name, status) VALUES (?, ?, ?)",
        ("Nizami str. 10", "Ali Aliyev", status),
    )
    connection.commit()
    return cursor.lastrowid


def change(client, order_id, status):
    return client.patch(f"/orders/{order_id}/status", json={"status": status})


def current_status(connection, order_id):
    row = connection.execute(
        "SELECT status FROM orders WHERE id = ?", (order_id,)
    ).fetchone()
    return row["status"]


def history(client, order_id):
    return client.get(f"/orders/{order_id}/history").json()


# Ssenari 1
def test_delivered_order_cannot_go_in_transit_again(client, connection):
    order_id = make_order(connection, "delivered")

    response = change(client, order_id, "in_transit")

    assert response.status_code == 409
    assert current_status(connection, order_id) == "delivered"
    assert history(client, order_id) == []


# Ssenari 2
def test_order_without_courier_cannot_go_in_transit(client, connection):
    order_id = make_order(connection, "created")

    response = change(client, order_id, "in_transit")

    assert response.status_code == 409
    assert current_status(connection, order_id) == "created"
    assert history(client, order_id) == []


# Ssenari 3
def test_assigned_order_can_go_in_transit(client, connection):
    order_id = make_order(connection, "assigned")

    response = change(client, order_id, "in_transit")

    assert response.status_code == 200
    assert response.json()["status"] == "in_transit"
    assert current_status(connection, order_id) == "in_transit"


# Ssenari 4
def test_order_in_transit_can_be_delivered(client, connection):
    order_id = make_order(connection, "in_transit")

    response = change(client, order_id, "delivered")

    assert response.status_code == 200
    assert response.json()["status"] == "delivered"
    assert current_status(connection, order_id) == "delivered"


# Ssenari 5
@pytest.mark.parametrize(
    "new_status", ["created", "assigned", "in_transit", "delivered"]
)
def test_cancelled_order_cannot_be_changed(client, connection, new_status):
    order_id = make_order(connection, "cancelled")

    response = change(client, order_id, new_status)

    assert response.status_code == 409
    assert current_status(connection, order_id) == "cancelled"
    assert history(client, order_id) == []


# Ssenari 6
def test_order_in_transit_cannot_be_cancelled(client, connection):
    order_id = make_order(connection, "in_transit")

    response = change(client, order_id, "cancelled")

    assert response.status_code == 409
    assert current_status(connection, order_id) == "in_transit"
    assert history(client, order_id) == []


# 5 x 5 = 25 cütün hamısı: yalnız bu 5 keçid qəbul edilməlidir
ALLOWED = {
    ("created", "assigned"),
    ("created", "cancelled"),
    ("assigned", "in_transit"),
    ("assigned", "cancelled"),
    ("in_transit", "delivered"),
}


@pytest.mark.parametrize("old", list(OrderStatus))
@pytest.mark.parametrize("new", list(OrderStatus))
def test_every_transition(client, connection, old, new):
    order_id = make_order(connection, old)

    response = change(client, order_id, new)

    if (old, new) in ALLOWED:
        assert response.status_code == 200
        assert current_status(connection, order_id) == new
    else:
        assert response.status_code == 409
        assert current_status(connection, order_id) == old


def test_history_records_changes_in_order_with_time(client, connection):
    order_id = make_order(connection, "created")

    for status in ["assigned", "in_transit", "delivered"]:
        assert change(client, order_id, status).status_code == 200

    records = history(client, order_id)
    assert [(r["old_status"], r["new_status"]) for r in records] == [
        ("created", "assigned"),
        ("assigned", "in_transit"),
        ("in_transit", "delivered"),
    ]
    assert all(r["changed_at"] for r in records)


def test_status_is_not_changed_if_history_fails(connection, monkeypatch):
    order_id = make_order(connection, "created")

    def fail(*args):
        raise RuntimeError("history failed")

    monkeypatch.setattr(repository, "add_history", fail)
    app.dependency_overrides[get_db] = lambda: connection
    client = TestClient(app, raise_server_exceptions=False)

    response = change(client, order_id, "assigned")
    app.dependency_overrides.clear()

    assert response.status_code == 500
    assert current_status(connection, order_id) == "created"


def test_unknown_status_is_rejected(client, connection):
    order_id = make_order(connection, "created")

    response = change(client, order_id, "no_such_status")

    assert response.status_code == 422
    assert current_status(connection, order_id) == "created"


def test_missing_order_returns_404(client):
    assert change(client, 999, "assigned").status_code == 404
    assert client.get("/orders/999/history").status_code == 404
