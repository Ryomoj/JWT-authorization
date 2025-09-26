from pydantic import BaseModel, ConfigDict, EmailStr


class AddUserRequestSchema(BaseModel):
    email: EmailStr
    password: str
    name: str
    surname: str


class AddUserSchema(BaseModel):
    email: EmailStr
    hashed_password: str
    name: str
    surname: str
    is_active: bool
    role: str | None = "user"

class LoginUserSchema(BaseModel):
    email: EmailStr
    password: str

class UserSchema(BaseModel):
    id: int
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)


class UserWithHashedPasswordSchema(UserSchema):
    hashed_password: str


class PatchUserPassword(BaseModel):
    name: str | None = None
    surname: str | None = None

class IsActiveUser(BaseModel):
    is_active: bool