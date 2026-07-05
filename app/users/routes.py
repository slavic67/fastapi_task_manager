import logging

from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm

from app.users.schema import UserRegisterRequest, UserLoginRequest, JWTResponse
from app.users.service import UserServiceDeps

router = APIRouter(prefix="/v1/auth", tags=["Auth"])
logger = logging.getLogger(__name__)


@router.post("/register", response_model=JWTResponse, status_code=201)
async def register(service: UserServiceDeps, data: UserRegisterRequest):
    token = await service.create(data)
    return JWTResponse(
        access_token=token,
    )


@router.post("/login", response_model=JWTResponse)
async def login(service: UserServiceDeps, data: UserLoginRequest):
    token = await service.authenticate(data)
    return JWTResponse(
        access_token=token,
    )

@router.post("/login/token",response_model=JWTResponse)
async def login_for_oauth(
        service: UserServiceDeps,
        data: OAuth2PasswordRequestForm = Depends()
):
    login_data = UserLoginRequest(email=data.username, password=data.password)
    token = await service.authenticate(login_data)
    return JWTResponse(
        access_token=token,
    )