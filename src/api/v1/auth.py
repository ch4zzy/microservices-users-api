from fastapi import APIRouter, HTTPException
from fastapi.params import Depends
from loguru import logger
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from api.dependencies import get_db_session
from database.models import User
from schemas.auth import TokenRequestSchema
from utils.jwt import create_access_token

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/token")
async def login(
        data: TokenRequestSchema,
        session: AsyncSession = Depends(get_db_session)
):
    logger.info(f"Login attempt: {data.email}")
    result = await session.execute(
        select(User).where(User.email == data.email)
    )

    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    token = create_access_token({
        "sub": data.email,
        "user_id": user.id,
        "role": data.role
    })
    logger.info(f"Login successful: {data.email}")
    return {"access_token": token}
