from typing import List
from pydantic import BaseModel


class RolePermissionsUpdate(BaseModel):
    role: str
    pages: List[str]


class UserPagesUpdate(BaseModel):
    username: str            # ← IMPORTANT: username ONLY
    pages: List[str]         # pages list
