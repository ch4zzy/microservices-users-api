from typing import Optional

from pydantic import BaseModel


class UserBase(BaseModel):
    name: str
    email: str


class UserResponse(UserBase):
    id: int

    class Config:
        from_attributes = True


class UserCreate(UserBase):
    ...


class UserPut(UserBase):
    ...


class UserPatch(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None


class UserList(BaseModel):
    users: list[UserResponse]
