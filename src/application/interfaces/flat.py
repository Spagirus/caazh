from abc import ABC, abstractmethod
from uuid import UUID

from src.application.dto.flat import FlatDTO
from src.domain.entities.flat import Flat
from src.domain.enums import Grade


class FlatRepository(ABC):

    @abstractmethod
    async def check_flats_in_house(self, house_id: UUID) -> bool | None:
        """проверка на существoвание квартир в доме, False - ecть, True - нету, None - дом не найден"""

    @abstractmethod
    async def create_flats(self, flats: list[Flat]) -> None:
        """сохранение квартир"""

    @abstractmethod
    async def get_flats(self, limit: int, offset: int, house_id: UUID | None, grade: Grade | None) -> tuple[list[FlatDTO], int]:
        """список квартир в формате пагинации"""
