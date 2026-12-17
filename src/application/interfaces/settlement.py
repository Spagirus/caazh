from abc import ABC, abstractmethod
from datetime import datetime
from uuid import UUID

from src.application.dto.settlement import PlaceInfoDTO, SettlementDTO


class SettlementRepository(ABC):
    @abstractmethod
    async def user_settled(self, user_uuid: UUID) -> bool:
        """проверка что юзер заселён или нет"""

    @abstractmethod
    async def get_place_info(self, place_id: UUID) -> PlaceInfoDTO | None:
        """Возвращает инфу о месте, квартире, доме"""

    @abstractmethod
    async def occupy_place(
        self,
        place_id: UUID,
        user_uuid: UUID,
        settled_at: datetime,
    ) -> bool:
        """занятие места, возвращает false, если место уже занято."""

    @abstractmethod
    async def get_settlements(
        self,
        limit: int,
        offset: int,
        house_id: UUID | None = None,
        flat_id: UUID | None = None,
        user_uuid: UUID | None = None,
    ) -> tuple[list[SettlementDTO], int]:
        """возвращает список занятых мест"""
