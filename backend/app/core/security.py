"""
CareerPilot AI -- Security Utilities
JWT token creation/verification and bcrypt password hashing.
All auth logic is centralized here. No security code anywhere else.
"""

from datetime import datetime, timedelta, timezone
from typing import Optional

import bcrypt as _bcrypt
from jose import JWTError, jwt

from app.core.config import settings

_BCRYPT_ROUNDS = 12


# ---- Password Utilities ------------------------------------------------

def hash_password(plain_password: str) -> str:
    """Hash a plain-text password using bcrypt directly (compatible with bcrypt 5.x)."""
    password_bytes = plain_password.encode("utf-8")
    hashed = _bcrypt.hashpw(password_bytes, _bcrypt.gensalt(rounds=_BCRYPT_ROUNDS))
    return hashed.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain-text password against a bcrypt hash."""
    try:
        return _bcrypt.checkpw(
            plain_password.encode("utf-8"),
            hashed_password.encode("utf-8"),
        )
    except Exception:
        return False


# ---- JWT Utilities -------------------------------------------------------

def create_access_token(
    subject: str,
    expires_delta: Optional[timedelta] = None,
) -> str:
    """
    Create a signed JWT access token.

    Args:
        subject: The user identifier (email or user_id as string).
        expires_delta: Optional custom expiration. Defaults to settings value.

    Returns:
        str: Signed JWT token string.
    """
    if expires_delta is None:
        expires_delta = timedelta(minutes=settings.access_token_expire_minutes)

    expire = datetime.now(timezone.utc) + expires_delta
    payload = {
        "sub": subject,
        "exp": expire,
        "iat": datetime.now(timezone.utc),
        "type": "access",
    }
    return jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_algorithm)


def decode_access_token(token: str) -> Optional[str]:
    """
    Decode and verify a JWT token.

    Args:
        token: The JWT token string.

    Returns:
        str | None: The subject (user email) if valid, else None.
    """
    try:
        payload = jwt.decode(
            token,
            settings.jwt_secret,
            algorithms=[settings.jwt_algorithm],
        )
        subject: Optional[str] = payload.get("sub")
        return subject
    except JWTError:
        return None
