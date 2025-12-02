from sqlalchemy import Column, String, Integer, DateTime
from datetime import datetime
from backend.database import Base


class RolePermission(Base):
    __tablename__ = "role_permissions"

    id = Column(Integer, primary_key=True, index=True)
    role = Column(String(50), nullable=False)
    page = Column(String(100), nullable=False)


class UserPageAccess(Base):
    __tablename__ = "user_page_access"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(200), nullable=False)  # USERNAME ONLY
    page = Column(String(100), nullable=False)
    updatedAt = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
