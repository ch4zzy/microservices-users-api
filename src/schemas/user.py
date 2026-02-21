from typing import Optional

from pydantic import BaseModel


class UserSchema(BaseModel):
    name: str
    email: str


class UserCreate(UserSchema):
    id: Optional[int] = None


class UserCreateResponse(UserSchema):
    id: int


class UserResponse(UserSchema):
    id: Optional[int] = None


class UserList(BaseModel):
    users: list[UserResponse]
