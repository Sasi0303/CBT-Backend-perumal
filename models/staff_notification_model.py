# pylint: disable=missing-module-docstring
# pylint: disable=missing-class-docstring

from datetime import datetime
from sqlalchemy import Column, String, DateTime, Boolean
from backend.database import Base


class StaffNotification(Base):
    __tablename__ = "staff_notifications"

    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    body = Column(String, nullable=False)

    sentBy = Column(String, nullable=False)
    sentByRole = Column(String, nullable=False)

    toType = Column(String, nullable=False)  # ALL_STAFF / ROLE / USER
    role = Column(String, nullable=True)
    userId = Column(String, nullable=True)

    createdAt = Column(DateTime, default=datetime.utcnow)
    isRead = Column(Boolean, default=False)
    readAt = Column(DateTime, nullable=True)
    updatedAt = Column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
