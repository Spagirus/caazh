from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.application.interfaces.flat import FlatRepository
from src.infrastructure.models import FlatModel, HouseModel


class FlatRepositoryImpl(FlatRepository):

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def check_flats_in_house(self, house_id: UUID) -> bool | None:
        house = await self._session.get(HouseModel, house_id)
        if house is None:
            return None
        stmt = select(FlatModel.id).join(FlatModel.house)
        result = await self._session.scalar(stmt)
        return result is None


