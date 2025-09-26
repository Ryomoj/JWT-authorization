from fastapi import APIRouter, HTTPException
from starlette import status


from api.dependencies import DatabaseDep, UserIdDep

router = APIRouter(prefix="/sensitive", tags=["Чувствительные ресурсы"])

@router.get("/sensitives")
async def get_sensitive_data(
        db: DatabaseDep,
        user_id: UserIdDep
):
    allowed_roles = ["moderator", "admin"]
    current_user = await db.users.get_one_or_none(id=user_id)
    if current_user.role not in allowed_roles:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Ваших прав недостаточно"
        )
    users = await db.users.get_all()
    return {"Status": "OK", "users": users}


@router.get("/private")
async def get_private_data(
        db: DatabaseDep,
        user_id: UserIdDep
):
    allowed_roles = ["admin"]
    current_user = await db.users.get_one_or_none(id=user_id)
    if current_user.role not in allowed_roles:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Ваших прав недостаточно"
        )
    return {"Status": "OK", "users": "Это абсолютно секретная информация"}