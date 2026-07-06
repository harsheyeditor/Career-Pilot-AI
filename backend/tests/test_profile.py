"""CareerPilot AI -- Profile Tests"""

import pytest
from fastapi.testclient import TestClient

@pytest.fixture
def auth_headers(client: TestClient, db_session):
    res = client.post(
        "/api/v1/auth/register",
        json={"email": "profile@example.com", "password": "password123", "full_name": "Profile User"}
    )
    token = res.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

def test_get_profile(client: TestClient, auth_headers):
    response = client.get("/api/v1/profile", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["full_name"] == "Profile User"
    assert data["profile_completion_pct"] > 0

def test_update_personal(client: TestClient, auth_headers):
    response = client.put(
        "/api/v1/profile/personal",
        headers=auth_headers,
        json={"country": "India", "state": "Karnataka"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["country"] == "India"
    assert data["state"] == "Karnataka"

def test_update_skills(client: TestClient, auth_headers):
    skills = [
        {"skill_name": "Python", "category": "PROGRAMMING", "level": "Expert"},
        {"skill_name": "SQL", "category": "DATA", "level": "Intermediate"}
    ]
    response = client.post("/api/v1/profile/skills", headers=auth_headers, json=skills)
    assert response.status_code == 200
    data = response.json()
    assert len(data["skills"]) == 2
    assert data["skills"][0]["skill_name"] == "Python"
    # Should update career DNA
    assert data["career_dna_json"] is not None

def test_update_goals(client: TestClient, auth_headers):
    response = client.put(
        "/api/v1/profile/goals",
        headers=auth_headers,
        json={
            "dream_role": "Machine Learning Engineer",
            "weekly_learning_hours": 15.0
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert data["career_goal"]["dream_role"] == "Machine Learning Engineer"

def test_get_career_dna(client: TestClient, auth_headers):
    # Set skills and goals to generate DNA
    client.post(
        "/api/v1/profile/skills",
        headers=auth_headers,
        json=[{"skill_name": "Python", "category": "PROGRAMMING", "level": "Expert"}]
    )
    client.put(
        "/api/v1/profile/professional",
        headers=auth_headers,
        json={"experience_years": 2.5}
    )
    client.put(
        "/api/v1/profile/goals",
        headers=auth_headers,
        json={"weekly_learning_hours": 10}
    )
    
    response = client.get("/api/v1/profile/career-dna", headers=auth_headers)
    assert response.status_code == 200
    dna = response.json()
    assert dna["programming"] > 0
    assert dna["experience"] == 25.0
    assert dna["learning"] == 25.0
