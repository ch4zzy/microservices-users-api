from fastapi import APIRouter
from starlette import status

from schemas.user import UserList, UserCreate, UserCreateResponse

router = APIRouter(prefix="/user", tags=["user"])


@router.get(
    "/list",
    response_model=UserList,
    status_code=status.HTTP_200_OK
)
async def list_users():
    return UserList(users=[])


@router.post(
    "",
    response_model=UserCreateResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_user(
        user: UserCreate
):

    return user.model_dump()
