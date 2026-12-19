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


def test_all_geoapify_endpoints_report_missing_key(monkeypatch):
    from backend.routers import distance, isochrone, reverse

    monkeypatch.setattr(distance, "API_KEY", None)
    monkeypatch.setattr(isochrone, "API_KEY", None)
    monkeypatch.setattr(reverse, "API_KEY", None)

    client = TestClient(app)
    assert client.get("/distance/matrix", params={"origins": "12.97,77.59", "destinations": "12.98,77.60"}).status_code == 503
    assert client.get("/isochrone/", params={"lat": 12.97, "lon": 77.59}).status_code == 503
    assert client.get("/reverse/", params={"lat": 12.97, "lon": 77.59}).status_code == 503
