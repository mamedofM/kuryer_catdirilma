import sqlite3

from fastapi.testclient import TestClient

from src.db.dependencies import get_db
from src.main import app


def _make_test_db() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    conn.execute(
        """
        CREATE TABLE couriers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT
        )
        """
    )
    conn.commit()
    return conn


def test_create_and_list_couriers():
    conn = _make_test_db()

    def override_get_db():
        try:
            yield conn
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db
    client = TestClient(app)

    created = client.post(
        "/couriers",
        json={"name": "Əli", "phone": "+994501112233"},
    )
    assert created.status_code == 201
    assert created.json()["name"] == "Əli"

    listed = client.get("/couriers")
    assert listed.status_code == 200
    assert len(listed.json()) == 1

    app.dependency_overrides.clear()
    conn.close()


def test_create_courier_empty_name_returns_400():
    conn = _make_test_db()

    def override_get_db():
        try:
            yield conn
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db
    client = TestClient(app)

    res = client.post("/couriers", json={"name": "   "})
    assert res.status_code == 400

    app.dependency_overrides.clear()
    conn.close()
