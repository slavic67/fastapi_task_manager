from pydantic import BaseModel


class UserLoginRequest(BaseModel):
    email: str
    password: str

    model_config = {"extra": "forbid"}

class JWTResponse(BaseModel):
    token: str | None

class UserRegisterRequest(BaseModel):
    email: str
    password: str

    model_config = {"extra": "forbid"}
