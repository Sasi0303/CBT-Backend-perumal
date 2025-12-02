from typing import Optional, Literal
from datetime import datetime
from pydantic import BaseModel, EmailStr

Role = Literal[
    "MASTER ADMIN",
    "SUPER ADMIN",
    "COURSE ADMIN",
    "ERP ADMIN",
    "DIGITAL MARKETING ADMIN",
    "DESIGNERS TEAM",
    "STAFF",
    "DEVELOPER ADMIN",
    "DEVELOPER",
    "STUDENT",
    "FINANCE ADMIN",
    "HUMAN RESOURCE",
]


class UserBase(BaseModel):
    username: str
    displayName: str
    role: Role
    email: Optional[EmailStr] = None
    phone: Optional[str] = None


class UserCreate(UserBase):
    password: str


class UserUpdate(BaseModel):
    username: Optional[str] = None
    displayName: Optional[str] = None
    role: Optional[Role] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    password: Optional[str] = None
    active: Optional[bool] = None


class UserOut(BaseModel):
    id: int
    username: str
    displayName: str
    role: Role
    email: Optional[EmailStr]
    phone: Optional[str]
    active: bool
    createdAt: datetime

    class Config:
        from_attributes = True
