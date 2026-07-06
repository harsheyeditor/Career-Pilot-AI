"""
CareerPilot AI — Backend Health Tests
Sprint 0: Verify all three health endpoints work correctly.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


class TestRootEndpoint:
    """Tests for GET /"""

    def test_root_returns_200(self) -> None:
        response = client.get("/")
        assert response.status_code == 200

    def test_root_response_structure(self) -> None:
        response = client.get("/")
        data = response.json()
        assert "success" in data
        assert "message" in data
        assert "data" in data
        assert "errors" in data

    def test_root_success_is_true(self) -> None:
        response = client.get("/")
        assert response.json()["success"] is True


class TestHealthEndpoint:
    """Tests for GET /health"""

    def test_health_returns_200(self) -> None:
        response = client.get("/health")
        assert response.status_code == 200

    def test_health_response_structure(self) -> None:
        response = client.get("/health")
        data = response.json()
        assert "success" in data
        assert "data" in data
        assert "status" in data["data"]
        assert "database" in data["data"]

    def test_health_database_is_healthy(self) -> None:
        response = client.get("/health")
        assert response.json()["data"]["database"] == "healthy"


class TestStatusEndpoint:
    """Tests for GET /api/v1/status"""

    def test_status_returns_200(self) -> None:
        response = client.get("/api/v1/status")
        assert response.status_code == 200

    def test_status_response_structure(self) -> None:
        response = client.get("/api/v1/status")
        data = response.json()
        assert data["success"] is True
        assert "api_version" in data["data"]
        assert "status" in data["data"]

    def test_status_api_version_is_v1(self) -> None:
        response = client.get("/api/v1/status")
        assert response.json()["data"]["api_version"] == "v1"

    def test_status_is_operational(self) -> None:
        response = client.get("/api/v1/status")
        assert response.json()["data"]["status"] == "operational"
