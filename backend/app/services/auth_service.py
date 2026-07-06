"""CareerPilot AI -- Auth Service"""

from typing import Optional
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.security import create_access_token, hash_password, verify_password
from app.repositories.user_repository import UserRepository
from app.repositories.profile_repository import ProfileRepository
from app.schemas.auth import LoginRequest, RegisterRequest, TokenResponse


class AuthService:
    def __init__(self, db: Session):
        self.user_repo = UserRepository(db)
        self.profile_repo = ProfileRepository(db)

    def register_user(self, data: RegisterRequest) -> TokenResponse:
        """Register a new user, create their empty profile, and return JWT."""
        if self.user_repo.email_exists(data.email):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered",
            )

        # Create User
        hashed = hash_password(data.password)
        user = self.user_repo.create(email=data.email, hashed_password=hashed)

        # Create Profile
        profile = self.profile_repo.create(user_id=user.id)
        
        # Optionally set full_name immediately if provided in registration
        if data.full_name:
            self.profile_repo.update(profile, full_name=data.full_name)
            # Re-calculate completion since we updated a field
            from app.services.profile_service import ProfileService
            profile_service = ProfileService(self.user_repo.db)
            profile_service._recalculate_computed_fields(profile)

        # Generate JWT
        token = create_access_token(subject=user.email)

        return TokenResponse(
            access_token=token,
            user_id=user.id,
            email=user.email,
            full_name=data.full_name,
        )

    def login_user(self, data: LoginRequest) -> TokenResponse:
        """Authenticate user and return JWT."""
        user = self.user_repo.get_by_email(data.email)
        
        if not user or not verify_password(data.password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
            
        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Inactive user",
            )

        token = create_access_token(subject=user.email)
        
        # Need profile to get full_name
        profile = self.profile_repo.get_by_user_id(user.id)
        
        return TokenResponse(
            access_token=token,
            user_id=user.id,
            email=user.email,
            full_name=profile.full_name if profile else None,
        )
