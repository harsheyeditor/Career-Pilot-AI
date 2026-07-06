"""CareerPilot AI -- Auth Tests"""

import pytest
from fastapi.testclient import TestClient

def test_register_user_success(client: TestClient, db_session):
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "test@example.com",
            "password": "strongpassword123",
            "full_name": "Test User"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"
    assert data["email"] == "test@example.com"
    assert data["full_name"] == "Test User"

def test_register_duplicate_email(client: TestClient, db_session):
    # First registration
    client.post(
        "/api/v1/auth/register",
        json={"email": "test2@example.com", "password": "password123", "full_name": "Test User"}
    )
    # Second registration
    response = client.post(
        "/api/v1/auth/register",
        json={"email": "test2@example.com", "password": "password123", "full_name": "Test User"}
    )
    assert response.status_code == 400
    assert "already registered" in response.json()["detail"]

def test_login_success(client: TestClient, db_session):
    client.post(
        "/api/v1/auth/register",
        json={"email": "login@example.com", "password": "password123", "full_name": "Test User"}
    )
    response = client.post(
        "/api/v1/auth/login",
        json={"email": "login@example.com", "password": "password123"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data

def test_login_wrong_password(client: TestClient, db_session):
    client.post(
        "/api/v1/auth/register",
        json={"email": "wrong@example.com", "password": "password123", "full_name": "Test User"}
    )
    response = client.post(
        "/api/v1/auth/login",
        json={"email": "wrong@example.com", "password": "wrongpassword"}
    )
    assert response.status_code == 401

def test_get_me(client: TestClient, db_session):
    register_res = client.post(
        "/api/v1/auth/register",
        json={"email": "me@example.com", "password": "password123", "full_name": "Test User"}
    )
    token = register_res.json()["access_token"]
    
    response = client.get(
        "/api/v1/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "me@example.com"
    assert data["full_name"] == "Test User"
