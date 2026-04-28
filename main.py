from contextlib import asynccontextmanager

from fastapi import FastAPI

from database import Base, engine
from middleware import add_process_time_header
from routers import auth_router, posts, users

@asynccontextmanager
async def lifespan(_: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    try:
        yield
    finally:
        await engine.dispose()

app = FastAPI(title="Blog API", lifespan=lifespan)
app.middleware("http")(add_process_time_header)

app.include_router(users.router)
app.include_router(auth_router.router)
app.include_router(posts.router)


@app.get("/")
def read_root():
    return {"message": "Blog API is running"}
