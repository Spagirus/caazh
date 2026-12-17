from datetime import datetime
from uuid import UUID
from zoneinfo import ZoneInfo

from src.application.dto.settlement import ListSettlementsDTO, SettlementDTO
from src.application.exceptions import (
    NoPlacesError,
    NotFoundError,
    PlaceAlreadyOccupiedError,
    SettlementError,
    UserAlreadySettledError,
)
from src.application.interfaces.flat import FlatRepository
from src.application.interfaces.house import HouseRepository
from src.application.interfaces.settlement import SettlementRepository
from src.application.interfaces.user import UserGateway
from src.domain.enums import GRADE_FOR_FLOOR, Grade


class SettlementService:
    def __init__(self, settlement_repo: SettlementRepository, house_repo: HouseRepository, user_repo: UserGateway, flat_repo: FlatRepository) -> None:
        self.settlement_repo = settlement_repo
        self.house_repo = house_repo
        self.flat_repo = flat_repo
        self.user_repo = user_repo

    async def _get_valid_grade(self, user_uuid: UUID) -> Grade:
        """фигня для проверки юзера, возвращает грейд для дальнейших действий"""
        user = await self.user_repo.get_user(user_uuid)
        if user is None:
            raise NotFoundError("сотрудник не найден")

        grade = user.check_valid_user()

        if await self.settlement_repo.user_settled(user_uuid):
            raise UserAlreadySettledError("сотрудник уже заселён")
        return grade

    async def manual_settled(self, user_uuid: UUID, place_id: UUID) -> SettlementDTO:
        user_grade = await self._get_valid_grade(user_uuid)
        place = await self.settlement_repo.get_place_info(place_id)
        if place is None:
            raise NotFoundError("место с данным id не найдено")
        if place.user_uuid is not None:
            raise PlaceAlreadyOccupiedError("Выбранное место уже занято")
        if place.grade != user_grade:
            raise SettlementError("Грейд сотрудника не соответствует грейду квартиры")
        if user_grade not in GRADE_FOR_FLOOR[place.flat_floor]:
            raise SettlementError("Сотрудник этого грейда не может проживать на этом этаже")
        now = datetime.now(ZoneInfo("Europe/Moscow"))
        occupied = await self.settlement_repo.occupy_place(
            place_id=place.place_id,
            user_uuid=user_uuid,
            settled_at=now
        )
        if not occupied:
            raise PlaceAlreadyOccupiedError("место уже успели занять")

        return SettlementDTO(
            place_id=place.place_id,
            place_num=place.place_num,
            flat_id=place.flat_id,
            flat_number=place.flat_number,
            grade=place.grade,
            house_id=place.house_id,
            house_name=place.house_name,
            house_address=place.house_address,
            user_uuid=user_uuid,
            settled_at=now,
        )
    async def settle_auto(self,user_id: UUID, house_id: UUID | None) -> SettlementDTO:
        user_grade = await self._get_valid_grade(user_id)

        if house_id is not None:
            house = await self.house_repo.search_by_id(house_id)
            if house is None:
                raise NotFoundError("дом с данным id не найден")
        flats, _ = await self.flat_repo.get_flats(
            limit=50,
            offset=0,
            house_id=house_id,
            grade=user_grade,
        )
        if not flats:
            raise NoPlacesError("нет доступных мест")
        now = datetime.now(ZoneInfo("Europe/Moscow"))
        for flat in flats:
            for place in flat.places:
                occupied = await self.settlement_repo.occupy_place(
                    place_id=place.id,
                    user_uuid=user_id,
                    settled_at=now
                )
                if occupied:
                    return SettlementDTO(
                        place_id=place.id,
                        place_num=place.place_num,
                        flat_id=flat.id,
                        flat_number=flat.number,
                        grade=flat.grade,
                        house_id=flat.house_id,
                        house_name=flat.house_name,
                        house_address=flat.house_address,
                        user_uuid=user_id,
                        settled_at=now
                    )
        raise NoPlacesError("Сорян, все места заняты")
    async def get_settlement(
            self,
            limit: int,
            offset: int,
            house_id: UUID | None = None,
            flat_id: UUID | None = None,
            user_uuid: UUID | None = None,
    ) -> ListSettlementsDTO:
        items, total = await self.settlement_repo.get_settlements(
            limit=limit,
            offset=offset,
            house_id=house_id,
            flat_id=flat_id,
            user_uuid=user_uuid
        )
        return ListSettlementsDTO(
            items=items,
            total=total,
            limit=limit,
            offset=offset,
        )

