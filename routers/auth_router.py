# pylint: disable=missing-function-docstring
# pylint: disable=missing-module-docstring
# pylint: disable=missing-class-docstring
# pylint: disable=too-many-arguments

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from passlib.context import CryptContext

from backend.database import get_db
from backend.jwt_handler import create_access_token
from backend.models.user_model import User
from backend.schemas.user_schema import UserOut

router = APIRouter(prefix="/auth", tags=["Auth"])

pwd_ctx = CryptContext(schemes=["bcrypt"], deprecated="auto")


@router.post("/login")
def login(username: str, password: str, db: Session = Depends(get_db)):
    # Get user by username
    user = db.query(User).filter(User.username == username).first()

    # Validate username or password
    if not user or not pwd_ctx.verify(password, user.passwordHash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
        )

    # Check user active status
    if not user.active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User is inactive",
        )

    # Generate JWT token with username + role + email
    token = create_access_token(
        {
            "sub": user.username,  # Username
            "role": user.role,  # User role
            "email": user.email,  # Email added
        }
    )

    # Response data
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": UserOut.from_orm(user),
    }
