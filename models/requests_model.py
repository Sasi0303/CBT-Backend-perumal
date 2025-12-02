# pylint: disable=missing-module-docstring
# pylint: disable=missing-class-docstring

from datetime import datetime

from sqlalchemy import Column, Integer, String, DateTime, Text

from backend.database import Base


class RequestItem(Base):
    __tablename__ = "requests"

    id = Column(Integer, primary_key=True, index=True)
    requester = Column(String(200), nullable=False)
    subject = Column(String(300), nullable=False)
    body = Column(Text, nullable=True)
    status = Column(String(50), default="OPEN")
    createdAt = Column(DateTime, default=datetime.utcnow)
    updatedAt = Column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
