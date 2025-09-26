from fastapi import APIRouter, HTTPException, status, Body
from api.dependencies import DatabaseDep

router = APIRouter(prefix="/change_roles", tags=["Сменить роль"])


@router.patch("/users/{user_id}/role", summary="Поменять роль")
async def change_user_role(
        db: DatabaseDep,
        user_id: int,
        new_role: str = Body(
        examples=["user", "moderator", "admin"]
        )
):
    valid_roles = ["user", "moderator", "admin"]

    if new_role not in valid_roles:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Введена неверная роль. Роли: {', '.join(valid_roles)}"
        )

    user = await db.users.get_one_or_none(id=user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Пользователь не найден"
        )
    user.role = new_role

    await db.commit()
    return {"Status": "OK", "User": user}

