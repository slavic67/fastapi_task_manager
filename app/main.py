from fastapi import FastAPI
from posts.routes import router as posts_router
from rand.routes import router as rand_router
app = FastAPI()

app.include_router(posts_router)
app.include_router(rand_router)