from datetime import datetime, timedelta

import jwt

from app.core.settings import Settings

settings = Settings()
ALGORITHM = "HS256"


def create_access_token(user_id: int) ->str:
    expire = datetime.now() + \
        timedelta(minutes=settings.auth.expire_minutes)
    payload = {"sub": str(user_id), "exp": expire}
    return jwt.encode(payload, settings.auth.secret, algorithm=ALGORITHM)


def decode_access_token(token: str) -> int | None:
    try:
        payload = jwt.decode(token, settings.auth.secret, algorithms=ALGORITHM)
        return int(payload["sub"])
    except(jwt.PyJWTError, ValueError, KeyError):
        return None