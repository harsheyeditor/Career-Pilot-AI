"""
CareerPilot AI -- Profile Schemas
Request and response Pydantic models for all profile endpoints.
"""

from typing import Optional
from pydantic import BaseModel, Field, HttpUrl


# ---- Skill ---------------------------------------------------------------

class SkillCreate(BaseModel):
    skill_name: str
    category: str
    level: str = Field(..., pattern="^(Beginner|Intermediate|Advanced|Expert)$")


class SkillResponse(BaseModel):
    id: int
    skill_name: str
    category: str
    level: str

    model_config = {"from_attributes": True}


# ---- Project -------------------------------------------------------------

class ProjectCreate(BaseModel):
    title: str
    category: str
    difficulty: str = Field(..., pattern="^(Beginner|Intermediate|Advanced)$")
    duration_months: Optional[int] = None
    github_url: Optional[str] = None
    description: Optional[str] = None


class ProjectResponse(BaseModel):
    id: int
    title: str
    category: str
    difficulty: str
    duration_months: Optional[int] = None
    github_url: Optional[str] = None
    description: Optional[str] = None

    model_config = {"from_attributes": True}


# ---- Certification -------------------------------------------------------

class CertificationCreate(BaseModel):
    name: str
    provider: str
    issue_date: Optional[str] = None
    credential_url: Optional[str] = None


class CertificationResponse(BaseModel):
    id: int
    name: str
    provider: str
    issue_date: Optional[str] = None
    credential_url: Optional[str] = None

    model_config = {"from_attributes": True}


# ---- Profile Sections ----------------------------------------------------

class PersonalUpdate(BaseModel):
    full_name: Optional[str] = None
    country: Optional[str] = None
    state: Optional[str] = None


class AcademicUpdate(BaseModel):
    degree: Optional[str] = None
    branch: Optional[str] = None
    college: Optional[str] = None
    graduation_year: Optional[int] = None
    cgpa: Optional[float] = Field(default=None, ge=0.0, le=10.0)


class ProfessionalUpdate(BaseModel):
    current_role: Optional[str] = None
    experience_years: Optional[float] = Field(default=None, ge=0.0)
    current_salary_lpa: Optional[float] = Field(default=None, ge=0.0)
    preferred_location: Optional[str] = None


class GoalUpdate(BaseModel):
    dream_role: Optional[str] = None
    dream_company: Optional[str] = None
    target_salary_lpa: Optional[float] = Field(default=None, ge=0.0)
    timeline_months: Optional[int] = Field(default=None, ge=1)
    weekly_learning_hours: Optional[float] = Field(default=None, ge=0.0, le=168.0)


# ---- Career DNA ----------------------------------------------------------

class CareerDNAResponse(BaseModel):
    programming: float = 0.0
    data: float = 0.0
    machine_learning: float = 0.0
    deep_learning: float = 0.0
    cloud: float = 0.0
    devops: float = 0.0
    visualization: float = 0.0
    databases: float = 0.0
    projects: float = 0.0
    experience: float = 0.0
    learning: float = 0.0


# ---- Full Profile --------------------------------------------------------

class GoalResponse(BaseModel):
    dream_role: Optional[str] = None
    dream_company: Optional[str] = None
    target_salary_lpa: Optional[float] = None
    timeline_months: Optional[int] = None
    weekly_learning_hours: Optional[float] = None

    model_config = {"from_attributes": True}


class FullProfileResponse(BaseModel):
    id: int
    user_id: int
    # Personal
    full_name: Optional[str] = None
    country: Optional[str] = None
    state: Optional[str] = None
    career_stage: Optional[str] = None
    # Academic
    degree: Optional[str] = None
    branch: Optional[str] = None
    college: Optional[str] = None
    graduation_year: Optional[int] = None
    cgpa: Optional[float] = None
    # Professional
    current_role: Optional[str] = None
    experience_years: Optional[float] = None
    current_salary_lpa: Optional[float] = None
    preferred_location: Optional[str] = None
    # Computed
    profile_completion_pct: float = 0.0
    career_dna_json: Optional[str] = None
    # Related
    skills: list[SkillResponse] = []
    projects: list[ProjectResponse] = []
    certifications: list[CertificationResponse] = []
    career_goal: Optional[GoalResponse] = None

    model_config = {"from_attributes": True}


class CompletionResponse(BaseModel):
    completion_pct: float
    completed_sections: list[str]
    missing_sections: list[str]
