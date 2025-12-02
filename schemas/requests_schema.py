from pydantic import BaseModel
from datetime import datetime


class RequestBase(BaseModel):
    fromUserId: str
    type: str
    payload: dict | None = None


class RequestCreate(RequestBase):
    pass


class RequestResponse(RequestBase):
    id: str
    status: str
    createdAt: datetime

    class Config:
        orm_mode = True
