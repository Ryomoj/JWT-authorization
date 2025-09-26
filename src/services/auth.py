from datetime import datetime, timezone, timedelta

import jwt
from fastapi import HTTPException
from fastapi.openapi.models import Response
from passlib.context import CryptContext

from config import settings
from schemas.users import AddUserRequestSchema, AddUserSchema, PatchUserPassword, IsActiveUser, LoginUserSchema
from services.base import BaseService


class AuthService(BaseService):
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

    def create_access_token(self, data: dict) -> str:
        to_encode = data.copy()
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )
        to_encode |= {"exp": expire}
        encoded_jwt = jwt.encode(
            to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM
        )
        return encoded_jwt

    def hash_password(self, password: str) -> str:
        return self.pwd_context.hash(password)

    def verify_password(self, plain_password, hashed_password):
        return self.pwd_context.verify(plain_password, hashed_password)

    def decode_token(self, token: str) -> dict:
        return jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=settings.JWT_ALGORITHM)


    async def register_user(self, data: AddUserRequestSchema, role):
        hashed_password = AuthService().hash_password(password=data.password)
        new_user_data = AddUserSchema(
            email=data.email,
            hashed_password=hashed_password,
            name=data.name,
            surname=data.surname,
            is_active=True,
            role=role
        )
        await self.db.users.add(new_user_data)
        await self.db.commit()


    async def login_user(self, data: LoginUserSchema, response: Response):
        user = await self.db.users.get_one_or_none(email=data.email)
        try:
            if user.is_active:
                user = await self.db.users.get_user_with_hashed_password(email=data.email)
                access_token = AuthService().create_access_token({"user_id": user.id})
                response.set_cookie("access_token", access_token)
                return access_token
            else:
                raise HTTPException(status_code=401, detail="Пользователь удален")
        except AttributeError as e:
            return "Такой пользователь не зарегистрирован"

    async def get_auth(self, user_id):
        user = await self.db.users.get_one_or_none(id=user_id)
        return user

    async def logout(self, response: Response) -> None:
        response.delete_cookie("access_token")

    async def edit_user(self, data: PatchUserPassword, user_id):
        await self.db.users.edit(data, id=user_id)
        await self.db.commit()

    async def delete_user(self, user_id, response: Response) -> None:
        new_data = IsActiveUser(is_active=False)
        await self.db.users.edit(new_data, id=user_id)
        await self.db.commit()
        response.delete_cookie("access_token")

