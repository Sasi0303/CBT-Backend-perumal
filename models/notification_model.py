from sqlalchemy import Column, String, Text, DateTime
from datetime import datetime
from backend.database import Base


class Notification(Base):
    __tablename__ = "notifications"

    id = Column(String, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    body = Column(Text, nullable=False)

    # Target
    target_type = Column(String(20), nullable=False)
    target_role = Column(String(50), nullable=True)
    target_user_usernames = Column(Text, nullable=True)

    # ⭐ AUTO SET (sender info)
    sentByUsername = Column(String(200), nullable=False)
    sentByRole = Column(String(100), nullable=False)

    createdAt = Column(DateTime, default=datetime.utcnow)
    updatedAt = Column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
