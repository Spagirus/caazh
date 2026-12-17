from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from src.application.exceptions import UniqueError
from src.application.interfaces.house import HouseRepository
from src.domain.entities.house import House
from src.infrastructure.models import FlatModel, HouseModel, PlaceModel


class HouseRepositoryImpl(HouseRepository):

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    @staticmethod
    def _to_domain(model: HouseModel) -> House:
        return House(id=model.id, name=model.name, address=model.address, created_at=model.created_at)

    @staticmethod
    def _to_model(house: House) -> HouseModel:
        return HouseModel(id=house.id, name=house.name, address=house.address, created_at=house.created_at)

    async def search_by_id(self, house_id: UUID) -> House | None:
        stmt = select(HouseModel).where(HouseModel.id == house_id)
        obj = await self._session.scalar(stmt)
        if obj is None:
            return None
        house = self._to_domain(obj)
        return house

    async def add_house(self, house: House) -> House:
        model = self._to_model(house)
        try:
            self._session.add(model)
            await self._session.commit()
        except IntegrityError:
            await self._session.rollback()
            raise UniqueError("Дом с таким адресом уже существует")
        await self._session.refresh(model)
        return house

    async def get_houses(self, limit: int, offset: int, name: str | None, address: str | None) -> tuple[list[House], int]:
        stmt = select(HouseModel)
        if name is not None:
            stmt = stmt.where(HouseModel.name == name)
        if address is not None:
            stmt = stmt.where(HouseModel.address == address)

        total = await self._session.scalar(select(func.count()).select_from(stmt.subquery())) or 0

        stmt = stmt.order_by(HouseModel.created_at.desc(), HouseModel.id.desc()).limit(limit).offset(offset)
        model = (await self._session.scalars(stmt)).all()
        return [self._to_domain(i) for i in model], total

    async def delete_house(self, house_id: UUID) -> None:
        house = await self._session.get(HouseModel, house_id)
        if house is None:
            return
        await self._session.delete(house)
        await self._session.commit()

    async def update_house(self, house: House) -> House | None:
        model = await self._session.get(HouseModel, house.id)
        if model is None:
            return None

        model.name = house.name
        model.address = house.address
        try:
            await self._session.commit()
        except IntegrityError:
            await self._session.rollback()
            raise UniqueError("Дом с таким адресом уже существует")
        return self._to_domain(model)

    async def check_user_for_house(self, house_id: UUID) -> UUID | None:
        stmt = (
            select(PlaceModel.id)
            .join(FlatModel, PlaceModel.flat_id == FlatModel.id)
            .where(
                FlatModel.house_id == house_id,
                PlaceModel.user_uuid.is_not(None),
            )
            .limit(1)
        )
        result = await self._session.scalar(stmt)
        return result
