import pytest
from fastapi.testclient import TestClient

from src.db.connection import get_connection
from src.db.dependencies import get_db
from src.db.migrate import run_migrations
from src.main import app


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


def create_order(client, address, recipient_name="Ali Aliyev"):
    response = client.post(
        "/orders", json={"address": address, "recipient_name": recipient_name}
    )
    assert response.status_code == 201
    return response.json()


def set_status(connection, order_id, status):
    connection.execute("UPDATE orders SET status = ? WHERE id = ?", (status, order_id))
    connection.commit()


def test_list_is_empty_at_start(client):
    response = client.get("/orders")

    assert response.status_code == 200
    assert response.json() == []


def test_list_returns_all_orders_in_creation_order(client):
    create_order(client, "Nizami str. 10")
    create_order(client, "Fizuli str. 5")

    response = client.get("/orders")

    assert response.status_code == 200
    addresses = [order["address"] for order in response.json()]
    assert addresses == ["Nizami str. 10", "Fizuli str. 5"]


def test_filter_returns_only_orders_with_given_status(client, connection):
    create_order(client, "Nizami str. 10")
    second = create_order(client, "Fizuli str. 5")
    set_status(connection, second["id"], "assigned")

    response = client.get("/orders", params={"status": "assigned"})

    assert response.status_code == 200
    body = response.json()
    assert len(body) == 1
    assert body[0]["id"] == second["id"]
    assert body[0]["status"] == "assigned"


def test_filter_created_excludes_orders_with_other_status(client, connection):
    first = create_order(client, "Nizami str. 10")
    second = create_order(client, "Fizuli str. 5")
    set_status(connection, second["id"], "assigned")

    response = client.get("/orders", params={"status": "created"})

    assert response.status_code == 200
    body = response.json()
    assert [order["id"] for order in body] == [first["id"]]


def test_filter_with_unknown_status_returns_empty_list(client):
    create_order(client, "Nizami str. 10")

    response = client.get("/orders", params={"status": "no_such_status"})

    assert response.status_code == 200
    assert response.json() == []
