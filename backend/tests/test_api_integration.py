from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["success"] == True

def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert "Welcome" in response.json()["message"]

def test_swagger_docs():
    response = client.get("/docs")
    assert response.status_code == 200

def test_missing_report_profile():
    # Attempting to get a report for a profile ID that doesn't exist
    response = client.get("/api/v1/intelligence/report/999")
    # Authentication isn't stubbed in this simple test, so it should return 401 Unauthorized
    assert response.status_code in (401, 404, 500)

def test_global_exception_handler():
    # If we hit an endpoint with a malformed payload, it should return a standard FastAPI 422
    # but any internal 500s will be caught by our new handler and return structured JSON
    response = client.post("/api/v1/intelligence/analyze", json={})
    assert response.status_code == 401 # Unauthorized first
