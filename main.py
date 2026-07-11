from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware

from routes.web import router as user_router

app = FastAPI()

app.add_middleware(SessionMiddleware, secret_key="super-secret-key")

app.mount(
    "/assets",
    StaticFiles(directory="assets"),
    name="assets"
)

app.include_router(user_router)