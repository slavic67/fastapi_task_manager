from random import random

from fastapi import FastAPI, Response, HTTPException

app = FastAPI()

class UnauthHTTPException(HTTPException):
    def __init__(self) -> None:
        super().__init__(401,"Не авторизован")

@app.get("/post/{post_id}")
def get_post(post_id: int):
    return {"id" : post_id}