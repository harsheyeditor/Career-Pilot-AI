# CareerPilot AI API Documentation

The backend exposes a highly decoupled set of endpoints designed around the Career Intelligence Engine.

## Global Headers
- `Authorization`: `Bearer <token>` (Required for all endpoints except Auth)

---

## 1. Authentication
### `POST /api/v1/auth/login`
Authenticates a user and returns a JWT.
- **Request**: `OAuth2PasswordRequestForm` (username, password)
- **Response**: `{"access_token": "string", "token_type": "bearer"}`
- **Validation**: 401 Unauthorized if credentials fail.

---

## 2. Profile Management
### `POST /api/v1/profiles/`
Creates or updates the user profile and triggers the Career DNA parsing.
- **Request**:
```json
{
  "full_name": "John Doe",
  "education_level": "B.Tech",
  "skills": ["Python", "SQL"],
  "experience_years": 2.5
}
```
- **Response**: `ProfileResponse` object containing parsed DNA.

---

## 3. Intelligence Engine (Core)
### `GET /api/v1/intelligence/report/{profile_id}`
Orchestrates the entire ML and Knowledge Base pipeline to generate a comprehensive report.
- **Method**: GET
- **Response**: 
```json
{
  "readiness": { "score": 75.0, "level": "Intermediate" },
  "skill_gap": { "missing_required": ["Docker"] },
  "recommendations": [ ... ],
  "roadmap": { ... },
  "predictions": {
    "salary": { "predicted_salary_lpa": 12.5, "confidence": "High" },
    "job_matches": { "top_matches": ["Data Scientist"] }
  }
}
```

### `POST /api/v1/intelligence/simulate`
Simulates the impact of learning a specific skill.
- **Request**: 
```json
{
  "profile_id": 1,
  "skill_to_learn": "Docker"
}
```
- **Response**: 
```json
{
  "before": { "readiness": 75.0, "salary_lpa": 12.5 },
  "after": { "readiness": 80.5, "salary_lpa": 14.0, "skill_added": "Docker" },
  "impact": { "salary_increase": "₹1.5L", "career_impact": "High" }
}
```

### `GET /api/v1/intelligence/decision_tree/{profile_id}`
Returns multiple branching paths for alternative career goals based on current DNA.
- **Response**: List of path options including `feasibility`, `estimated_months`, and `salary_potential_lpa`.
