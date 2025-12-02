from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.models.user_model import User
from backend.jwt_handler import get_current_user
from backend.database import get_db
from backend.models.permissions_model import RolePermission, UserPageAccess
from backend.schemas.permissions_schema import (
    RolePermissionsUpdate,
    UserPagesUpdate,
)

router = APIRouter(prefix="/permissions", tags=["Permissions"])


# ======================================================
#  ROLE → GET PAGES
# ======================================================
@router.get("/role/{role}", response_model=List[str])
def get_role_pages(
    role: str,
    db: Session = Depends(get_db),
    _current=Depends(get_current_user),
):
    rows = db.query(RolePermission).filter(RolePermission.role == role).all()
    return [r.page for r in rows]


# ======================================================
#  ROLE → SET PAGES
# ======================================================
@router.post("/role", response_model=List[str])
def set_role_pages(
    payload: RolePermissionsUpdate,
    db: Session = Depends(get_db),
    _current=Depends(get_current_user),
):
    # clear old permissions
    db.query(RolePermission).filter(
        RolePermission.role == payload.role
    ).delete(synchronize_session=False)

    # add new pages
    for page in payload.pages:
        db.add(RolePermission(role=payload.role, page=page))

    db.commit()

    # return updated pages
    rows = db.query(RolePermission).filter(
        RolePermission.role == payload.role
    ).all()

    return [r.page for r in rows]


# ======================================================
#  COMMON HELPER (username-based)
# ======================================================
def get_final_user_pages(db: Session, username: str):

    username = username.upper()  # normalize

    # find user using username
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(404, "User not found")

    # 1. ROLE permissions
    role_rows = db.query(RolePermission).filter(
        RolePermission.role == user.role
    ).all()
    role_pages = {r.page for r in role_rows}

    # 2. USER specific permissions
    user_rows = db.query(UserPageAccess).filter(
        UserPageAccess.username == username
    ).all()
    user_pages = {u.page for u in user_rows}

    # final merge
    return list(role_pages.union(user_pages))


# ======================================================
#  USER → GET pages (username-based)
# ======================================================
@router.get("/user/{username}", response_model=List[str])
def get_user_pages(
    username: str,
    db: Session = Depends(get_db),
    _current=Depends(get_current_user),
):
    return get_final_user_pages(db, username)


# ======================================================
#  USER → SET pages (username-based)
# ======================================================
@router.post("/user", response_model=List[str])
def set_user_pages(
    payload: UserPagesUpdate,
    db: Session = Depends(get_db),
    _current=Depends(get_current_user),
):
    username = payload.username.upper()

    # user check
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(404, "User not found")

    # existing user-specific pages
    existing_rows = db.query(UserPageAccess).filter(
        UserPageAccess.username == username
    ).all()
    existing_pages = {row.page for row in existing_rows}

    new_pages = set(payload.pages)
    final_pages = existing_pages.union(new_pages)

    # clear old
    db.query(UserPageAccess).filter(
        UserPageAccess.username == username
    ).delete(synchronize_session=False)

    # insert updated pages
    for page in final_pages:
        db.add(UserPageAccess(username=username, page=page))

    db.commit()

    return get_final_user_pages(db, username)
