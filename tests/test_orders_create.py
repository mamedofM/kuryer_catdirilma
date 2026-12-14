import pytest
from fastapi.testclient import TestClient

from src.db.connection import get_connection
from src.db.dependencies import get_db
from src.db.migrate import run_migrations
from src.main import app


@pytest.fixture
def client():
    connection = get_connection(":memory:")
    run_migrations(connection)

    def override_get_db():
        yield connection

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()
    connection.close()


def test_create_order_returns_created_order(client):
    response = client.post(
        "/orders",
        json={"address": "Nizami str. 10", "recipient_name": "Ali Aliyev"},
    )

    assert response.status_code == 201
    body = response.json()
    assert body["id"] == 1
    assert body["address"] == "Nizami str. 10"
    assert body["recipient_name"] == "Ali Aliyev"
    assert body["status"] == "created"
    assert body["created_at"]


def test_create_order_ignores_status_sent_by_client(client):
    response = client.post(
        "/orders",
        json={
            "address": "Nizami str. 10",
            "recipient_name": "Ali Aliyev",
            "status": "delivered",
        },
    )

    assert response.status_code == 201
    assert response.json()["status"] == "created"


def test_create_order_with_empty_address_is_rejected(client):
    response = client.post(
        "/orders", json={"address": "", "recipient_name": "Ali Aliyev"}
    )

    assert response.status_code == 422


def test_create_order_with_blank_address_is_rejected(client):
    response = client.post(
        "/orders", json={"address": "   ", "recipient_name": "Ali Aliyev"}
    )

    assert response.status_code == 422


def test_create_order_without_address_is_rejected(client):
    response = client.post("/orders", json={"recipient_name": "Ali Aliyev"})

    assert response.status_code == 422


def test_create_order_with_empty_recipient_is_rejected(client):
    response = client.post(
        "/orders", json={"address": "Nizami str. 10", "recipient_name": ""}
    )

    assert response.status_code == 422
