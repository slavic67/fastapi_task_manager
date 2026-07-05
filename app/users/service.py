import logging
from typing import Annotated

from fastapi import HTTPException, Depends

from app.users.model import User
from app.users.repository import UserRepositoryDeps
from app.users.schema import UserRegisterRequest
from app.users.security import hash_password

logger = logging.getLogger(__name__)

def get_user_service(
        user_repo: UserRepositoryDeps,
):
    return UserService(user_repo)

class UserService:

    def __init__(self, user_repo: UserRepositoryDeps):
        self.user_repo = user_repo


    async def create(self,data: UserRegisterRequest):
        user = await self.user_repo.get_by_email(data.email)
        if user:
            raise HTTPException(400, "User already exists")
        hashed = hash_password(data.password)
        user = User(email=data.email, hashed_password=hashed)
        return await self.user_repo.save(user)

UserServiceDeps = Annotated[UserService, Depends(get_user_service)]
