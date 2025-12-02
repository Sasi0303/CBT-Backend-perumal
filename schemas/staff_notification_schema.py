from pydantic import BaseModel
from typing import Optional


class StaffNotificationCreate(BaseModel):
    title: str
    body: str
    sentBy: str
    sentByRole: str
    toType: str  # ALL_STAFF / ROLE / USER
    role: Optional[str] = None
    userId: Optional[str] = None

    class Config:
        orm_mode = True
