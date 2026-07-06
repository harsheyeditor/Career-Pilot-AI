"""CareerPilot AI -- Auth API Endpoints"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user
from app.database.session import get_db
from app.models.user import User
from app.schemas.auth import LoginRequest, RegisterRequest, TokenResponse, UserResponse
from app.schemas.response import success_response
from app.services.auth_service import AuthService
from app.services.profile_service import ProfileService

router = APIRouter(tags=["Authentication"])


@router.post("/register", response_model=TokenResponse)
def register(
    request: RegisterRequest,
    db: Session = Depends(get_db),
):
    """Register a new user and return a JWT."""
    service = AuthService(db)
    return success_response(data=service.register_user(request).model_dump(), message="User registered successfully")


@router.post("/login", response_model=TokenResponse)
def login(
    request: LoginRequest,
    db: Session = Depends(get_db),
):
    """Authenticate user and return a JWT."""
    service = AuthService(db)
    return success_response(data=service.login_user(request).model_dump())


@router.get("/me", response_model=UserResponse)
def get_me(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get current user information and profile completion status."""
    profile_service = ProfileService(db)
    profile = profile_service.get_profile(current_user.id)
    
    return success_response(data=UserResponse(
        id=current_user.id,
        email=current_user.email,
        is_active=current_user.is_active,
        created_at=current_user.created_at,
        full_name=profile.full_name if profile else None,
        career_stage=profile.career_stage if profile else None,
        profile_completion_pct=profile.profile_completion_pct if profile else 0.0,
    ).model_dump())


@router.post("/logout")
def logout():
    """
    Logout is handled client-side by deleting the JWT token.
    This endpoint exists for future-proofing (e.g., token blacklisting).
    """
    return {"message": "Logged out successfully"}
