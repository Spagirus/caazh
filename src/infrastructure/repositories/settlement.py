from datetime import datetime
from uuid import UUID

from sqlalchemy import func, select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from src.application.dto.settlement import PlaceInfoDTO, SettlementDTO
from src.application.exceptions import UserAlreadySettledError
from src.application.interfaces.settlement import SettlementRepository
from src.infrastructure.models import FlatModel, HouseModel, PlaceModel


class SettlementRepositoryImpl(SettlementRepository):
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def user_settled(self, user_uuid: UUID) -> bool:
        stmt = select(PlaceModel.id).where(PlaceModel.user_uuid == user_uuid).limit(1)
        result = await self._session.scalar(stmt)
        return result is not None

    async def get_place_info(self, place_id: UUID) -> PlaceInfoDTO | None:
        place = await self._session.get(PlaceModel, place_id)
        if place is None:
            return None

        flat = await self._session.get(FlatModel, place.flat_id)
        if flat is None:
            return None

        house = await self._session.get(HouseModel, flat.house_id)
        if house is None:
            return None

        all_places = (
            await self._session.scalars(select(PlaceModel).where(PlaceModel.flat_id == flat.id))
        ).all()
        occupied_places = sum(1 for p in all_places if p.user_uuid is not None)


        return PlaceInfoDTO(
            place_id=place.id,
            place_num=place.place_num,
            user_uuid=place.user_uuid,
            settled_at=place.settled_at,
            flat_id=flat.id,
            flat_number=flat.number,
            grade=flat.grade,
            house_id=flat.house_id,
            house_name=house.name,
            house_address=house.address,
            flat_floor=flat.floor,
            total_places=len(all_places),
            occupied_places=occupied_places,
        )

    async def occupy_place(
        self,
        place_id: UUID,
        user_uuid: UUID,
        settled_at: datetime,
    ) -> bool:
        await self._session.rollback()
        stmt = (
            update(PlaceModel)
            .where(PlaceModel.id == place_id, PlaceModel.user_uuid.is_(None))
            .values(user_uuid=user_uuid, settled_at=settled_at)
            .returning(PlaceModel.id)
        )

        try:
            updated_id = await self._session.scalar(stmt)
            await self._session.commit()
        except IntegrityError as exc:
            await self._session.rollback()
            raise UserAlreadySettledError("cотрудник уже заселён на другое место") from exc

        return updated_id is not None

    async def get_settlements(
            self,
            limit: int,
            offset: int,
            house_id: UUID | None = None,
            flat_id: UUID | None = None,
            user_uuid: UUID | None = None,
    ) -> tuple[list[SettlementDTO], int]:

        stmt = (
            select(PlaceModel)
            .join(FlatModel, PlaceModel.flat_id == FlatModel.id)
            .where(PlaceModel.user_uuid.is_not(None))
        )

        if house_id is not None:
            stmt = stmt.where(FlatModel.house_id == house_id)
        if flat_id is not None:
            stmt = stmt.where(PlaceModel.flat_id == flat_id)
        if user_uuid is not None:
            stmt = stmt.where(PlaceModel.user_uuid == user_uuid)
        total = await self._session.scalar(select(func.count()).select_from(stmt.subquery())) or 0
        stmt = (
            stmt.options(selectinload(PlaceModel.flat).selectinload(FlatModel.house))
            .order_by(FlatModel.house_id, FlatModel.floor, FlatModel.number, PlaceModel.place_num)
            .limit(limit)
            .offset(offset)
        )
        places = (await self._session.scalars(stmt)).all()

        items: list[SettlementDTO] = []
        for place in places:
            if place.user_uuid is None or place.settled_at is None:
                continue
            items.append(
                SettlementDTO(
                    place_id=place.id,
                    place_num=place.place_num,
                    flat_id=place.flat.id,
                    flat_number=place.flat.number,
                    grade=place.flat.grade,
                    house_id=place.flat.house.id,
                    house_name=place.flat.house.name,
                    house_address=place.flat.house.address,
                    user_uuid=place.user_uuid,
                    settled_at=place.settled_at,
                )
            )
        return items, total
