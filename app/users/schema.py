from pydantic import BaseModel


class UserLoginRequest(BaseModel):
    email: str
    password: str

    model_config = {"extra": "forbid"}


class JWTResponse(BaseModel):
    access_token: str | None
    token_type: str = "bearer"


class UserRegisterRequest(BaseModel):
    email: str
    password: str

    model_config = {"extra": "forbid"}
