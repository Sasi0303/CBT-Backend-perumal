# pylint: disable=missing-module-docstring
# pylint: disable=missing-class-docstring


from datetime import datetime
from sqlalchemy import Column, String, DateTime, Integer, Text

from backend.database import Base


class PlatformCredential(Base):
    __tablename__ = "platform_credentials"

    id = Column(Integer, primary_key=True, index=True)
    website = Column(String(200), nullable=False)
    username = Column(String(200), nullable=False)
    # NOTE: For real production, encrypt this; plain text for demo
    password = Column(String(255), nullable=True)
    notes = Column(Text, nullable=True)
    createdAt = Column(DateTime, default=datetime.utcnow)
    updatedAt = Column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
