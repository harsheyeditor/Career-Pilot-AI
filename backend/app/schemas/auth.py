"""
CareerPilot AI -- Auth Schemas
Request and response models for authentication endpoints.
"""

from datetime import datetime

from pydantic import BaseModel, EmailStr, field_validator


class RegisterRequest(BaseModel):
    """User registration payload."""

    email: EmailStr
    password: str
    full_name: str

    @field_validator("password")
    @classmethod
    def password_strength(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError("Password must be at least 8 characters")
        return v

    @field_validator("full_name")
    @classmethod
    def name_not_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Full name cannot be empty")
        return v.strip()


class LoginRequest(BaseModel):
    """User login payload."""

    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    """Successful authentication response."""

    access_token: str
    token_type: str = "bearer"
    user_id: int
    email: str
    full_name: str | None


class UserResponse(BaseModel):
    """Current user info (GET /me)."""

    id: int
    email: str
    is_active: bool
    created_at: datetime
    full_name: str | None = None
    career_stage: str | None = None
    profile_completion_pct: float = 0.0

    model_config = {"from_attributes": True}
