"""
CareerPilot AI -- FastAPI Dependencies
Reusable dependencies for route handlers.
"""

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.security import decode_access_token
from app.database.session import get_db
from app.models.user import User
from app.repositories.user_repository import UserRepository

bearer_scheme = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_db),
) -> User:
    """
    FastAPI dependency that extracts and validates the JWT token,
    then loads the current user from the database.

    Usage:
        @router.get("/me")
        def me(user: User = Depends(get_current_user)):
            ...

    Raises:
        HTTPException 401: If token is missing, invalid, or user not found.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired token",
        headers={"WWW-Authenticate": "Bearer"},
    )

    token = credentials.credentials
    email = decode_access_token(token)

    if email is None:
        raise credentials_exception

    user_repo = UserRepository(db)
    user = user_repo.get_by_email(email)

    if user is None or not user.is_active:
        raise credentials_exception

    return user
