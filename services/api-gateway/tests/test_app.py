import json
from unittest.mock import Mock

import app as gateway


def test_health():
    client = gateway.app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"
    assert response.json["service"] == "api-gateway"


def test_get_orders(monkeypatch):
    upstream = Mock()
    upstream.json.return_value = [{"id": 1, "product": "Laptop"}]
    upstream.status_code = 200

    monkeypatch.setattr(gateway.requests, "get", lambda *args, **kwargs: upstream)

    client = gateway.app.test_client()
    response = client.get("/api/orders")

    assert response.status_code == 200
    assert response.json[0]["product"] == "Laptop"


def test_create_order(monkeypatch):
    upstream = Mock()
    upstream.json.return_value = {"id": 2, "product": "Mouse"}
    upstream.status_code = 201

    monkeypatch.setattr(gateway.requests, "post", lambda *args, **kwargs: upstream)

    client = gateway.app.test_client()
    response = client.post(
        "/api/orders",
        json={"product": "Mouse", "quantity": 2}
    )

    assert response.status_code == 201
    assert response.json["product"] == "Mouse"


def test_inventory_cache_hit(monkeypatch):
    cached_inventory = [{"id": 1, "name": "Laptop", "stock": 20}]

    monkeypatch.setattr(
        gateway.cache,
        "get",
        lambda key: json.dumps(cached_inventory)
    )

    client = gateway.app.test_client()
    response = client.get("/api/inventory")

    assert response.status_code == 200
    assert response.json["source"] == "redis-cache"
    assert response.json["data"] == cached_inventory


def test_orders_service_unavailable(monkeypatch):
    import requests

    def raise_error(*args, **kwargs):
        raise requests.ConnectionError("Service unavailable")

    monkeypatch.setattr(gateway.requests, "get", raise_error)

    client = gateway.app.test_client()
    response = client.get("/api/orders")

    assert response.status_code == 503
    assert response.json["error"] == "Order service unavailable"
