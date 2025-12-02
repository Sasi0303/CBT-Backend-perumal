from pydantic import BaseModel
from typing import Optional


class StaffCreate(BaseModel):
    displayName: str
    email: Optional[str] = None
    phone: Optional[str] = None
    department: Optional[str] = None
    position: Optional[str] = None
    monthlySalary: Optional[str] = None
    yearlySalary: Optional[str] = None


class StaffOut(BaseModel):
    id: str
    displayName: str
    department: Optional[str]
    position: Optional[str]
    phone: Optional[str]
    status: str

    class Config:
        orm_mode = True
