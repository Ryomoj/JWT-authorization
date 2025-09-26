from fastapi import APIRouter, Response, Body

from api.dependencies import UserIdDep, DatabaseDep
from schemas.users import AddUserRequestSchema, PatchUserPassword, LoginUserSchema
from services.auth import AuthService

router = APIRouter(prefix="/auth", tags=["Авторизация и аутентификация"])


@router.post("/register", summary="Регистрация")
async def register_user(
        db: DatabaseDep,
        data: AddUserRequestSchema = Body(
        openapi_examples={
            "1": {
                "summary": "user",
                "value": {
                    "email": "user@yandex.ru",
                    "password": "123456",
                    "name" : "Галина",
                    "surname": "Ивановна"
                },
            },
            "2": {
                "summary": "moderator",
                "value": {
                    "email": "moder@to.r",
                    "password": "leet1337",
                    "name" : "Валерий",
                    "surname": "Сюткин"
                },
            },
            "3": {
                "summary": "admin",
                "value": {
                    "email": "admin@dm.in",
                    "password": "31415926",
                    "name" : "Товарищ",
                    "surname": "Подполковник"
                },
            },
        }
    ),
):
    if data.email == "moder@to.r":
        role = "moderator"
    elif data.email == "admin@dm.in":
        role = "admin"
    else:
        role = "user"

    await AuthService(db).register_user(data, role=role)
    return {"Status": "OK"}


@router.post("/login", summary="Аутентификация")
async def login_user(response: Response,
                     db: DatabaseDep,
                     data: LoginUserSchema = Body(
                         openapi_examples={
            "1": {
                "summary": "user",
                "value": {
                    "email": "user@yandex.ru",
                    "password": "123456"
                },
            },
            "2": {
                "summary": "moderator",
                "value": {
                    "email": "moder@to.r",
                    "password": "leet1337"
                },
            },
            "3": {
                "summary": "admin",
                "value": {
                    "email": "admin@dm.in",
                    "password": "31415926"
                },
            },
        })):
    access_token = await AuthService(db).login_user(data, response)
    return {"access_token": access_token}


@router.get("/me", summary="Получить свой токен")
async def get_auth(user_id: UserIdDep, db: DatabaseDep):
    user = await db.users.get_one_or_none(id=user_id)
    return user


@router.post("/logout", summary="Выйти из аккаунта")
async def logout(response: Response):
    response.delete_cookie("access_token")

    return {"Status": "Ok"}

@router.patch('/edit', summary="Изменить свои данные")
async def edit_user(data: PatchUserPassword, db: DatabaseDep, user_id: UserIdDep):
    await AuthService(db).edit_user(data, user_id=user_id)

    return {"Status": "Ok"}

@router.delete('/delete', summary="Мягкое удаление аккаунта")
async def delete_user(user_id: UserIdDep, db: DatabaseDep):
    await AuthService(db).delete_user(user_id=user_id)

    return {"Status": "Ok"}