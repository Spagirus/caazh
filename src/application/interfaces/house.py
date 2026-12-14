from abc import ABC, abstractmethod
from uuid import UUID

from src.domain.entities.house import House


class HouseRepository(ABC):
    @abstractmethod
    async def search_by_id(self, house_id: UUID) -> House | None:
        """поиск дома по его айди, возвращает дом или None"""

    @abstractmethod
    async def add_house(self, house: House) -> House:
        """создание дома"""

    @abstractmethod
    async def get_houses(self, limit: int, offset: int, name: str | None, address: str | None) -> tuple[list[House], int]:
        """вывод списка домов в флрмате пагинации с фильтрами по имени и адресу"""

    @abstractmethod
    async def delete_house(self, house_id: UUID) -> None:
        """удаление дома по айди"""

    @abstractmethod
    async def update_house(self, house: House) -> House | None:
        """изменение дома"""

    @abstractmethod
    async def check_user_for_house(self, house_id: UUID) -> UUID | None:
        """поиск сотрудников заселённых в дом"""
