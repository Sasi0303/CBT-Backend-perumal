from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from passlib.context import CryptContext

from backend.database import get_db
from backend.models.user_model import User
from backend.schemas.user_schema import UserCreate, UserUpdate, UserOut

router = APIRouter(prefix="/users", tags=["Users"])
pwd_ctx = CryptContext(schemes=["bcrypt"], deprecated="auto")


@router.get("/", response_model=List[UserOut])
def list_users(
    q: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    query = db.query(User)
    if q:
        q_like = f"%{q}%"
        query = query.filter(
            (User.username.ilike(q_like))
            | (User.displayName.ilike(q_like))
            | (User.email.ilike(q_like))
        )
    return query.order_by(User.id.desc()).all()


# CREATE USER (username always uppercase)
@router.post("/create_user", response_model=UserOut)
def create_user(payload: UserCreate, db: Session = Depends(get_db)):
    # Always store username in UPPERCASE
    username_upper = payload.username.strip().upper()

    # Check existing
    if (
        db.query(User)
        .filter(func.lower(User.username) == username_upper.lower())
        .first()
    ):
        raise HTTPException(status_code=400, detail="Username already exists")

    hashed = pwd_ctx.hash(payload.password)

    user = User(
        username=username_upper,  # STORE UPPERCASE ONLY
        displayName=payload.displayName.strip(),
        role=payload.role,
        email=payload.email,
        phone=payload.phone,
        passwordHash=hashed,
        active=True,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


# GET BY USERNAME (case-insensitive)
@router.get("/{username}", response_model=UserOut)
def get_user(username: str, db: Session = Depends(get_db)):
    user = db.query(User).filter(
        func.lower(User.username) == username.lower()).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


# UPDATE BY USERNAME (case-insensitive)
@router.put("/{username}", response_model=UserOut)
def update_user(username: str,
                payload: UserUpdate, db: Session = Depends(get_db)):
    user = db.query(User).filter(
        func.lower(User.username) == username.lower()).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # If username updated → store uppercase only
    if payload.username:
        user.username = payload.username.strip().upper()

    if payload.displayName:
        user.displayName = payload.displayName.strip()
    if payload.role:
        user.role = payload.role
    if payload.email:
        user.email = payload.email
    if payload.phone:
        user.phone = payload.phone
    if payload.active is not None:
        user.active = payload.active
    if payload.password:
        user.passwordHash = pwd_ctx.hash(payload.password)

    db.commit()
    db.refresh(user)
    return user


# DELETE BY USERNAME (case-insensitive)
@router.delete("/{username}")
def delete_user(username: str, db: Session = Depends(get_db)):
    user = db.query(User).filter(func.lower(
        User.username) == username.lower()).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    db.delete(user)
    db.commit()
    return {"detail": "User deleted"}
