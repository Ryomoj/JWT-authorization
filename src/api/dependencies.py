from typing import Annotated
from fastapi import Depends, HTTPException, Request

from database import async_session_maker
from services.auth import AuthService
from utils.db_manager import DBManager


def get_token(request: Request) -> str:
    token = request.cookies.get("access_token", None)
    if not token:
        raise HTTPException(status_code=401, detail="Вы не предоставили токен доступа")
    return token


def get_current_user_id(token: str = Depends(get_token)) -> int:
    user_data = AuthService().decode_token(token)
    return user_data["user_id"]


UserIdDep = Annotated[int, Depends(get_current_user_id)]


async def get_db():
    async with DBManager(session_factory=async_session_maker) as db:
        yield db


DatabaseDep = Annotated[DBManager, Depends(get_db)]
