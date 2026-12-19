from fastapi.testclient import TestClient
from backend.main import app


def test_health_endpoint():
    response = TestClient(app).get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_geocode_requires_api_key(monkeypatch):
    from backend.routers import geocode

    monkeypatch.setattr(geocode, "API_KEY", None)
    response = TestClient(app).get("/geocode/search", params={"text": "Bengaluru"})
    assert response.status_code == 503
