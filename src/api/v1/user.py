from fastapi import APIRouter, HTTPException
from starlette import status

from schemas.user import UserList, UserCreate, UserResponse, UserPatch, UserPut

router = APIRouter(prefix="/user", tags=["user"])

users = UserList(
    users=[
        UserResponse(id=1, name="John Doe", email="john@example.com"),
        UserResponse(id=2, name="Jane Smith", email="jane@example.com"),
    ]
)


@router.get(
    "/list",
    response_model=UserList,
    status_code=status.HTTP_200_OK
)
async def list_users():
    return users


@router.get(
    "/{user_id}",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK
)
async def get_user(user_id: int):
    for index, user in enumerate(users.users):
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")


@router.post(
    "",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_user(
        user: UserCreate
):
    new_id = max([u.id for u in users.users], default=0) + 1
    new_user = UserResponse(
        id=new_id,
        name=user.name,
        email=user.email
    )
    users.users.append(new_user)
    return new_user.model_dump()


@router.put(
    "/{user_id}",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK
)
async def update_user(user_id: int, user: UserPut):
    for index, existing_user in enumerate(users.users):
        if existing_user.id == user_id:
            updated_user = UserResponse(
                id=user_id,
                name=user.name,
                email=user.email
            )
            users.users[index] = updated_user
            return updated_user
    raise HTTPException(status_code=404, detail="User not found")


@router.patch(
    "/{user_id}",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK
)
async def partial_update_user(user_id: int, user: UserPatch):
    for existing_user in users.users:
        if existing_user.id == user_id:
            update_data = user.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(existing_user, field, value)
            return existing_user
    raise HTTPException(status_code=404, detail="User not found")


@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_user(user_id: int):
    for index, user in enumerate(users.users):
        if user.id == user_id:
            users.users.pop(index)
            return
    raise HTTPException(status_code=404, detail="User not found")
