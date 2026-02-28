from fastapi import APIRouter, HTTPException
from fastapi.params import Depends
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from api.dependencies import get_db_session, get_current_user
from database.models import User
from schemas.user import UserList, UserCreate, UserResponse, UserPatch, UserPut

router = APIRouter(prefix="/user", tags=["user"], dependencies=[Depends(get_current_user)])


@router.get(
    "/list",
    response_model=UserList,
    status_code=status.HTTP_200_OK
)
async def list_users(
        session: AsyncSession = Depends(get_db_session)
):
    users = await session.execute(select(User))
    users = users.scalars().all()
    return UserList(users=users)


@router.get(
    "/{user_id}",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK
)
async def get_user(
        user_id: int,
        session: AsyncSession = Depends(get_db_session)
):
    user = await session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.post(
    "",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_user(
        user: UserCreate,
        session: AsyncSession = Depends(get_db_session)
):
    new_user = User(**user.model_dump())
    session.add(new_user)
    try:
        await session.commit()
        await session.refresh(new_user)
        return new_user

    except IntegrityError:
        await session.rollback()
        raise HTTPException(
            status_code=400,
            detail="User with this email already exists"
        )


@router.put(
    "/{user_id}",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK
)
async def update_user(
        user_id: int,
        user_data: UserPut,
        session: AsyncSession = Depends(get_db_session)
):
    user = await session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    for field, value in user_data.model_dump().items():
        setattr(user, field, value)

    try:
        await session.commit()
        await session.refresh(user)
        return user

    except IntegrityError:
        await session.rollback()
        raise HTTPException(
            status_code=400,
            detail="User with this email already exists"
        )


@router.patch(
    "/{user_id}",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK
)
async def partial_update_user(
        user_id: int,
        user_data: UserPatch,
        session: AsyncSession = Depends(get_db_session)
):
    user = await session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    update_data = user_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(user, field, value)

    try:
        await session.commit()
        await session.refresh(user)
        return user

    except IntegrityError:
        await session.rollback()
        raise HTTPException(
            status_code=400,
            detail="User with this email already exists"
        )


@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_user(
        user_id: int,
        session: AsyncSession = Depends(get_db_session)
):
    user = await session.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    await session.delete(user)
    await session.commit()
