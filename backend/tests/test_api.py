from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_describes_api_service():
    response = client.get("/")
    assert response.status_code == 200
    body = response.json()
    assert body["name"] == "CareerChoice API"
    assert body["status"] == "starter"
    assert body["docs"] == "/docs"


def test_health_endpoint_reports_service_status():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["service"] == "careerchoice-api"


def test_openapi_document_is_available():
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert response.json()["info"]["title"] == "CareerChoice API"
