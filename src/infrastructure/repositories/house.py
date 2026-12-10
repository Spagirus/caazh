from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.entities.house import House
from src.infrastructure.models.house import HouseModel
from src.infrastructure.repositories.repositories import HouseRepository


class HouseRepositoryImpl(HouseRepository):

    def __init__(self, session: AsyncSession):
        self._session = session

    @staticmethod
    def _to_domain(model: HouseModel) -> House:
        return House(id=model.id, name=model.name, address=model.address, created_at=model.created_at)

    @staticmethod
    def _to_model(house: House) -> HouseModel:
        return HouseModel(id=house.id, name=house.name, address=house.address, created_at=house.created_at)

    async def search_by_id(self, id: UUID) -> House:
        stmt = select(HouseModel).where(HouseModel.id == id)
        _obj = await self._session.scalar(stmt)
        return self._to_domain(_obj) if _obj is not None else None

    async def add_house(self, house: House) -> House:
        model = self._to_model(house)
        self._session.add(model)
        await self._session.commit()
        await self._session.refresh(model)
        return house

    async def get_houses(self, limit: int, offset: int, name: str, address: str):
        stmt = select(HouseModel)
        if name is not None:
            stmt = stmt.where(HouseModel.name == name)
        if address is not None:
            stmt = stmt.where(HouseModel.address == address)

        total = await self._session.scalar(select(func.count()).select_from(stmt.subquery()))

        stmt = stmt.order_by(HouseModel.created_at.desc()).limit(limit).offset(offset)
        return list((await self._session.scalars(stmt)).all()), total

    async def delete_house(self, id: UUID) -> None:
        house = await self.search_by_id(id)
        model = self._to_model(house)
        await self._session.delete(model)
        await self._session.commit()

    async def update_house(self, house: House) -> House:
        model = self._to_model(house)
        await self._session.commit()
        await self._session.refresh(model)
        return house
