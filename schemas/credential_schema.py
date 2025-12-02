from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class CredentialCreate(BaseModel):
    website: str
    username: str
    password: str
    notes: Optional[str] = ""


class CredentialOut(BaseModel):
    id: int
    website: str
    username: str
    notes: Optional[str]
    createdAt: datetime

    class Config:
        from_attributes = True
