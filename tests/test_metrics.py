from fastapi.testclient import TestClient

from app.main import app


def test_metrics():
    with TestClient(app) as client:
        client.get("/health")
        r = client.get("/metrics")
        assert r.status_code == 200
        assert "http_requests_total" in r.text
