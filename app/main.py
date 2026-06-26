from enum import Enum
from random import random

from fastapi import FastAPI, Response, HTTPException
from fastapi.params import Query

app = FastAPI()


class SortOrder(str, Enum):
    asc = "asc"
    desc = "desc"

class UnauthHTTPException(HTTPException):
    def __init__(self) -> None:
        super().__init__(401,"Не авторизован")

@app.get("/post/{post_id}")
def get_post(post_id: int):
    return {"id" : post_id}

@app.get("/posts")
def get_posts(
        limit: int =10,
        offset : int = Query(0, ge=0),
        tags: list[str] = Query([]),
        order: SortOrder = SortOrder.asc,
):
    return {"limit": limit, "offset": offset, "tags": tags, "order": order}