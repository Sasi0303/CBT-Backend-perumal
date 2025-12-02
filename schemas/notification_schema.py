from typing import List, Optional, Literal
from datetime import datetime
from pydantic import BaseModel, field_validator, model_validator

TargetType = Literal["ALL", "ROLE", "USERS"]


class NotificationCreate(BaseModel):
    title: str
    body: str
    target_type: TargetType = "ALL"
    target_role: Optional[str] = None
    target_user_usernames: Optional[List[str]] = None

    # Auto clean based on target_type
    @model_validator(mode="before")
    def clean_fields(cls, values):
        ttype = values.get("target_type")
        trole = values.get("target_role")
        tusers = values.get("target_user_usernames")

        # ALL → clear both
        if ttype == "ALL":
            values["target_role"] = None
            values["target_user_usernames"] = []

        # ROLE → role required
        elif ttype == "ROLE":
            if not trole:
                raise ValueError(
                    "target_role is required when target_type='ROLE'"
                )
            values["target_user_usernames"] = []

        # USERS → usernames required
        elif ttype == "USERS":
            if not tusers:
                raise ValueError(
                    "target_user_usernames is required when target_type="
                    "'USERS'"
                )
            values["target_role"] = None

        return values

    # Normalize usernames (uppercase)
    @field_validator("target_user_usernames", mode="before")
    def normalize_usernames(cls, v):
        if not v:
            return []
        return [u.strip().upper() for u in v]


class NotificationOut(BaseModel):
    id: str
    title: str
    body: str
    target_type: TargetType
    target_role: Optional[str]
    target_user_usernames: Optional[List[str]]

    # ⭐⭐ NEW — sender details added
    sentByUsername: str
    sentByRole: str

    createdAt: datetime

    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.isoformat(),
        }
