import os

os.environ["DB_PASSWORD"] = "test-password"
os.environ["SKIP_DB_INIT"] = "true"

from app import app
import app as order_module


def test_create_order_requires_product():
    client = app.test_client()

    response = client.post("/orders", json={"quantity": 2})

    assert response.status_code == 400
    assert response.json["error"] == "Product is required"


def test_create_order_rejects_invalid_quantity():
    client = app.test_client()

    response = client.post(
        "/orders",
        json={"product": "Laptop", "quantity": 0}
    )

    assert response.status_code == 400
    assert response.json["error"] == "Quantity must be a positive integer"


def test_create_order_rejects_string_quantity():
    client = app.test_client()

    response = client.post(
        "/orders",
        json={"product": "Laptop", "quantity": "2"}
    )

    assert response.status_code == 400


def test_create_order_success(monkeypatch):
    class FakeConnection:
        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc_value, traceback):
            return False

        def execute(self, query, params):
            return self

        def fetchone(self):
            return {
                "id": 10,
                "product": "Laptop",
                "quantity": 2,
                "status": "created"
            }

    monkeypatch.setattr(
        order_module,
        "get_db_connection",
        lambda: FakeConnection()
    )

    client = app.test_client()
    response = client.post(
        "/orders",
        json={"product": "Laptop", "quantity": 2}
    )

    assert response.status_code == 201
    assert response.json["product"] == "Laptop"
    assert response.json["quantity"] == 2


def test_get_orders_success(monkeypatch):
    class FakeConnection:
        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc_value, traceback):
            return False

        def execute(self, query):
            return self

        def fetchall(self):
            return [{"id": 1, "product": "Mouse", "quantity": 3}]

    monkeypatch.setattr(
        order_module,
        "get_db_connection",
        lambda: FakeConnection()
    )

    client = app.test_client()
    response = client.get("/orders")

    assert response.status_code == 200
    assert response.json[0]["product"] == "Mouse"
