# src/main.py
from dishka import make_async_container
from dishka.integrations.fastapi import setup_dishka
from fastapi import FastAPI

from src.ioc import AppProvider
from src.presentation.exception_handler import exception_handlers
from src.presentation.routers.house import router as house_router


app = FastAPI()
app.include_router(house_router)
exception_handlers(app)
container = make_async_container(AppProvider())
setup_dishka(container, app)
