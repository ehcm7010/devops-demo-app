from fastapi.testclient import TestClient

from app.main import app


def test_get_existing_item():
    with TestClient(app) as client:
        created = client.post("/items", json={"name": "monitor"})
        item_id = created.json()["id"]

        r = client.get(f"/items/{item_id}")
        assert r.status_code == 200
        assert r.json() == {"id": item_id, "name": "monitor"}


def test_get_missing_item_returns_404():
    with TestClient(app) as client:
        r = client.get("/items/2147483647")
        assert r.status_code == 404
        assert r.json() == {"detail": "Item no encontrado"}


def test_get_item_with_invalid_id_returns_422():
    with TestClient(app) as client:
        r = client.get("/items/abc")
        assert r.status_code == 422


def test_get_item_with_id_zero_returns_422():
    with TestClient(app) as client:
        r = client.get("/items/0")
        assert r.status_code == 422


def test_get_item_with_id_too_large_returns_422():
    with TestClient(app) as client:
        r = client.get("/items/2147483648")
        assert r.status_code == 422