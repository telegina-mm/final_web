from pydantic import BaseModel, EmailStr, Field, field_validator


class User(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: str = "user"
    createdAt: str


class UserCreate(BaseModel):
    username: str = Field(
        min_length=3,
        max_length=50,
        pattern=r"^\S+$",
        description="Username must be 3-50 characters without spaces",
    )
    email: EmailStr
    password: str = Field(
        min_length=6, max_length=72, description="Password must be 6-72 characters"
    )

    @field_validator("password")
    @classmethod
    def password_no_spaces(cls, v: str) -> str:
        if " " in v:
            raise ValueError("Password should not contain spaces")
        return v


class UserUpdate(BaseModel):
    username: str | None = Field(
        None,
        min_length=3,
        max_length=50,
        pattern=r"^\S+$",
        description="Username must be 3-50 characters without spaces",
    )
    email: EmailStr | None = None
    password: str | None = Field(
        None,
        min_length=6,
        max_length=72,
        description="Password must be 6-72 characters",
    )

    @field_validator("password")
    @classmethod
    def password_no_spaces(cls, v: str | None) -> str | None:
        if v and " " in v:
            raise ValueError("Password should not contain spaces")
        return v


class UserInDB(User):
    password_hash: str


class UserLogin(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
