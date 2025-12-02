from fastapi import FastAPI
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from fastapi.middleware.cors import CORSMiddleware

from backend.database import Base, engine, SessionLocal

# ✅ Existing routers
from backend.routers.auth_router import router as AuthRouter
from backend.routers.users_router import router as UsersRouter
from backend.routers.notifications_router import router as NotifRouter
from backend.routers.credentials_router import router as CredRouter
from backend.routers.permissions_router import router as PermRouter
from backend.routers.requests_router import router as RequestsRouter

# ✅ NEW STAFF & STAFF NOTIFICATION ROUTERS
from backend.routers.staff_routers import router as StaffRouter
from backend.routers.staff_notification_routers import (
    router as StaffNotifRouter)

# ✅ Models
from backend.models.user_model import User
from backend.models.permissions_model import RolePermission
from sqlalchemy.exc import IntegrityError


# ✅ Password hashing system
# Prefer bcrypt when a proper bcrypt backend is available; otherwise fall back
# to pbkdf2_sha256. Avoid calling `pwd_ctx.hash()` at import-time because that
# can force passlib to introspect the bcrypt module and raise noisy errors.
try:
    import bcrypt as _bcrypt  # type: ignore

    # Some builds of bcrypt expose metadata via __about__; if missing, treat as
    # unavailable.
    if getattr(_bcrypt, "__about__", None) is None:
        raise ImportError("bcrypt backend missing metadata")

    pwd_ctx = CryptContext(schemes=["bcrypt"], deprecated="auto")
except Exception:  # pylint: disable=broad-except
    pwd_ctx = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")


# ✅ Create DB tables
Base.metadata.create_all(bind=engine)


# ✅ Initialize FastAPI app
app = FastAPI(title="CODE BLAZA TECHNOLOGY Backend API")


# ✅ CORS Setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # set frontend URL if needed
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ✅ INCLUDE ALL ROUTERS (Correct Order)
app.include_router(AuthRouter)
app.include_router(UsersRouter)
app.include_router(NotifRouter)
app.include_router(CredRouter)
app.include_router(PermRouter)
app.include_router(RequestsRouter)

# ✅ NEW — HR STAFF & STAFF NOTIFICATION MODULES
app.include_router(StaffRouter)
app.include_router(StaffNotifRouter)


# ✅ Startup seeding
@app.on_event("startup")
def seed_initial_data():
    db: Session = SessionLocal()
    try:
        # ✅ Seed master admin safely (check username OR email)
        if not db.query(User).filter(
            (User.username == "master") | (
                User.email == "master@codeblaza.com")
        ).first():
            master = User(
                username="master",
                displayName="Master Admin",
                role="MASTER ADMIN",
                email="master@codeblaza.com",
                phone="1234567890",
                passwordHash=pwd_ctx.hash("master123"),
                active=True,
            )
            db.add(master)

        # ✅ Seed super admin safely (check username OR email)
        if not db.query(User).filter(
            (User.username == "PrabuCBT001") | (
                User.email == "super@codeblaza.com")
        ).first():
            super_admin = User(
                username="PrabuCBT001",
                displayName="Prabu CBT",
                role="SUPER ADMIN",
                email="super@codeblaza.com",
                phone="0987654321",
                passwordHash=pwd_ctx.hash("super123"),
                active=True,
            )
            db.add(super_admin)

        try:
            db.commit()
        except IntegrityError:
            # If another process inserted the same rows concurrently, rollback.
            db.rollback()

        # ✅ Seed full access for MASTER + SUPER
        pages = [
            "MASTER_ADMIN_PAGE",
            "SUPER_ADMIN_PAGE",
            "HUMAN_RESOURCE_PAGE",
            "FINANCE_ADMIN_PAGE",
            "COURSE_ADMIN_PAGE",
            "DIGITAL_MARKETING_ADMIN_PAGE",
            "ERP_ADMIN_PAGE",
            "DEVELOPER_ADMIN_PAGE",
            "COURSE_STAFF_PAGE",
            "DESIGNING_TEAM_PAGE",
            "DEVELOPER_PAGE",
            "STAFF_PAGE",
            "STUDENT_PAGE",
        ]

        def ensure_role_has_all(role: str):
            existing = {
                r.page
                for r in db.query(RolePermission)
                .filter(RolePermission.role == role)
                .all()
            }
            for p in pages:
                if p not in existing:
                    db.add(RolePermission(role=role, page=p))

        ensure_role_has_all("MASTER ADMIN")
        ensure_role_has_all("SUPER ADMIN")

        db.commit()

    finally:
        db.close()
