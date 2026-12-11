from fastapi.testclient import TestClient
from app.main import app


def test_create_and_list_items():
    with TestClient(app) as client:
        created = client.post("/items", json={"name": "teclado"})
        assert created.status_code == 201
        assert created.json()["name"] == "teclado"

        listed = client.get("/items")
        assert listed.status_code == 200
        assert any(item["name"] == "teclado" for item in listed.json())
