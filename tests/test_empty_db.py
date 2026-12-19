from fastapi.testclient import TestClient

from app.database import get_conn
from app.main import app


def drop_items():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("DROP TABLE IF EXISTS items;")
        conn.commit()


def test_list_with_empty_database():
    drop_items()
    # Sin "with": no se ejecuta el lifespan, así que init_db no corre.
    client = TestClient(app)
    r = client.get("/items")
    assert r.status_code == 200
    assert r.json() == []


def test_create_with_empty_database():
    drop_items()
    client = TestClient(app)
    r = client.post("/items", json={"name": "ratón"})
    assert r.status_code == 201
    assert r.json()["name"] == "ratón"
