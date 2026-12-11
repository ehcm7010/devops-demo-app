from fastapi.testclient import TestClient

from app.main import app


def test_version():
    with TestClient(app) as client:
        r = client.get("/version")
        assert r.status_code == 200
        assert r.json() == {"version": "v2"}
