from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from dishka import make_async_container
from dishka.integrations.fastapi import setup_dishka
from fastapi import FastAPI

from src.ioc import AppProvider
from src.presentation.exception_handler import exception_handlers
from src.presentation.routers.flat import router as flat_router
from src.presentation.routers.house import router as house_router
from src.presentation.routers.settlement import router as settlement_router
from src.presentation.routers.user import router as user_router


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    yield
    await app.state.dishka_container.close()

app = FastAPI(lifespan=lifespan)
app.include_router(house_router)
app.include_router(flat_router)
app.include_router(settlement_router)
app.include_router(user_router)
exception_handlers(app)
container = make_async_container(AppProvider())
setup_dishka(container, app)
