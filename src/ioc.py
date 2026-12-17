
from collections.abc import AsyncIterator

import httpx
import uuid6
from dishka import Provider, Scope, provide
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from src.application.interfaces.house import HouseRepository
from src.application.interfaces.id_gen import Uuid7Generator
from src.application.interfaces.settlement import SettlementRepository
from src.application.interfaces.user import UserGateway
from src.application.service.flat import FlatService
from src.application.service.house import HouseService
from src.application.service.settlement import SettlementService
from src.application.service.user import UserService
from src.config import Settings
from src.infrastructure.gateway.user import UserGatewayImpl
from src.infrastructure.repositories.flat import FlatRepository, FlatRepositoryImpl
from src.infrastructure.repositories.house import HouseRepositoryImpl
from src.infrastructure.repositories.settlement import SettlementRepositoryImpl


class AppProvider(Provider):
    @provide(scope=Scope.APP)
    def get_settings(self) -> Settings:
        return Settings()

    @provide(scope=Scope.APP)
    def get_id(self) -> Uuid7Generator:
        return uuid6.uuid7

    @provide(scope=Scope.APP)
    async def get_engine(self, settings: Settings) -> AsyncIterator[AsyncEngine]:
        engine = create_async_engine(settings.base_url, echo=True)
        yield engine
        await engine.dispose()

    @provide(scope=Scope.APP)
    async def get_session_maker(self, engine: AsyncEngine) -> async_sessionmaker[AsyncSession]:
        return async_sessionmaker(engine, expire_on_commit=False)

    @provide(scope=Scope.APP)
    async def get_client(self, settings: Settings) -> AsyncIterator[httpx.AsyncClient]:
        async with httpx.AsyncClient(
            base_url=str(settings.platform_url),
            headers={
                "X-API-KEY": settings.x_api_key.get_secret_value(),
                "Content-Type": "application/json"
            },
            timeout=settings.timeout_seconds,
                trust_env=False
        ) as client:
            yield client

    user_gateway = provide(UserGatewayImpl, provides=UserGateway, scope=Scope.APP)

    @provide(scope=Scope.REQUEST)
    async def get_session(self, session_maker: async_sessionmaker[AsyncSession]) -> AsyncIterator[AsyncSession]:
        async with session_maker() as session:
            yield session

    house_repo = provide(
        HouseRepositoryImpl,
        provides=HouseRepository,
        scope=Scope.REQUEST,
    )

    house_service = provide(HouseService, scope=Scope.REQUEST)

    flat_repo = provide(FlatRepositoryImpl, provides=FlatRepository, scope=Scope.REQUEST)

    flat_service = provide(FlatService, scope=Scope.REQUEST)

    settlement_repo = provide(SettlementRepositoryImpl, provides=SettlementRepository, scope=Scope.REQUEST,)

    settlement_service = provide(SettlementService, scope=Scope.REQUEST)

    user_service = provide(UserService, scope=Scope.REQUEST)
