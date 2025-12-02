# pylint: disable=missing-class-docstring
# pylint: disable=missing-module-docstring

from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from backend.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(300), index=True, nullable=False)
    displayName = Column(String(300), nullable=False)
    role = Column(String(200), nullable=False)
    email = Column(String(200), unique=True, index=True, nullable=False)
    phone = Column(String(10), nullable=True)
    passwordHash = Column(String(300), nullable=False)
    active = Column(Boolean, default=True)
    createdAt = Column(DateTime, default=datetime.utcnow)
    updatedAt = Column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
