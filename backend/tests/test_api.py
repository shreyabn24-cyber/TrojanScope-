from fastapi.testclient import TestClient

from backend.app.main import app

client = TestClient(app)


def test_health_and_request_id():
    response = client.get("/health", headers={"X-Request-ID": "test-request"})
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert response.headers["X-Request-ID"] == "test-request"


def test_resources_loads_catalogue():
    response = client.get("/api/resources")
    assert response.status_code == 200
    assert response.json()
    assert all("url" in item and "status" in item for item in response.json())


def test_status_is_explicitly_unmeasured():
    response = client.get("/api/status")
    assert response.status_code == 200
    assert response.json()["measured"] is False
    assert response.json()["message"] == "No results yet."


def test_manifest_is_a_list():
    response = client.get("/api/data/manifest")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
