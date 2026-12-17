from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from src.application.dto.flat import FlatDTO, PlaceDTO
from src.application.exceptions import HouseNotEmptyError
from src.application.interfaces.flat import FlatRepository
from src.domain.entities.flat import Flat
from src.domain.enums import Grade
from src.infrastructure.models import FlatModel, HouseModel, PlaceModel


class FlatRepositoryImpl(FlatRepository):

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def check_flats_in_house(self, house_id: UUID) -> bool | None:
        house = await self._session.get(HouseModel, house_id)
        if house is None:
            return None
        stmt = select(FlatModel.id).where(FlatModel.house_id == house_id).limit(1)
        result = await self._session.scalar(stmt)
        return result is None

    async def create_flats(self, flats: list[Flat]) -> None:
        if not flats:
            return None
        flat_models: list[FlatModel] = []

        for flat in flats:
            place_models = [
                PlaceModel(id=place.id, flat_id=flat.id, place_num=place.num_place)
                for place in flat.places
            ]
            flat_models.append(
                FlatModel(
                    id=flat.id,
                    house_id=flat.house_id,
                    grade=flat.grade,
                    floor=flat.floor,
                    number=flat.number,
                    places=place_models,
                )
            )

        try:
            self._session.add_all(flat_models)
            await self._session.commit()
        except IntegrityError as exc:
            await self._session.rollback()
            raise HouseNotEmptyError("квартиры в этом доме уже сгенерированы") from exc

    async def get_flats(self, limit: int, offset: int, house_id: UUID | None, grade: Grade | None) -> tuple[list[FlatDTO], int]:
        stmt = select(FlatModel).join(PlaceModel, PlaceModel.flat_id == FlatModel.id).where(PlaceModel.user_uuid.is_(None)).distinct()

        if house_id is not None:
            stmt = stmt.where(FlatModel.house_id == house_id)
        if grade is not None:
            stmt = stmt.where(FlatModel.grade == grade)

        total = await self._session.scalar(select(func.count()).select_from(stmt.subquery())) or 0
        stmt = stmt.options(selectinload(FlatModel.house), selectinload(FlatModel.places)).order_by(FlatModel.house_id,FlatModel.floor, FlatModel.number).limit(limit).offset(offset)
        models = (await self._session.scalars(stmt)).all()

        result: list[FlatDTO] = []
        for model in models:
            free_places: list[PlaceDTO] = []
            for place in model.places:
                if place.user_uuid is None:
                    free_places.append(PlaceDTO(id=place.id,place_num=place.place_num))
            result.append(
                FlatDTO(
                    id=model.id,
                    house_id=model.house_id,
                    grade=model.grade,
                    floor=model.floor,
                    number=model.number,
                    house_name=model.house.name,
                    house_address=model.house.address,
                    places=free_places
                )
            )
        return result, total
