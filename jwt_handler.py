"""JWT helper functions: create/decode tokens and current-user dependency.

This module provides helpers used across the API for JWT encoding,
decoding and a FastAPI dependency returning the authenticated user.
"""

from datetime import datetime, timedelta

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
from sqlalchemy.orm import Session

from backend.core.config import settings
from backend.database import get_db
from backend.models.user_model import User


def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = (
        datetime.utcnow()
        + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    to_encode.update({"exp": expire})
    token = jwt.encode(
        to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM
    )
    return token


security = HTTPBearer()


def decode_token(token: str) -> dict:
    """Decode and validate a JWT, raising HTTPException on failure."""
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM]
        )
        return payload
    except JWTError as exc:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid or expired token",
        ) from exc


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db),
) -> User:
    """FastAPI dependency that returns the current authenticated user."""
    token = credentials.credentials
    payload = decode_token(token)
    username: str | None = payload.get("sub")

    if username is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Invalid token"
        )

    user = db.query(User).filter(User.username == username).first()
    if not user or not user.active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User disabled or not found",
        )
    return user
