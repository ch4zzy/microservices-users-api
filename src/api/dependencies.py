from collections.abc import AsyncGenerator

from fastapi import HTTPException, Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.requests import Request

from utils.jwt import verify_token


def _get_state_service(request: Request, service_name: str):
    if not hasattr(request.app.state, service_name):
        raise HTTPException(
            status_code=500,
            detail=f"Service '{service_name}' is not initialized in app state."
        )
    return getattr(request.app.state, service_name)


async def get_db_session(request: Request) -> AsyncGenerator[AsyncSession, None]:
    _get_state_service(request, "db")
    db_manager = request.app.state.db

    async with db_manager.session() as session:
        yield session


security = HTTPBearer()


async def get_current_user(
        credentials: HTTPAuthorizationCredentials = Depends(security)
):
    try:
        payload = verify_token(credentials.credentials)
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
