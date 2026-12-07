from abc import ABC, abstractmethod
from uuid import UUID

from src.domain.entities.house import House


class HouseRepository(ABC):
    @abstractmethod
    async def search_by_id(self, id: UUID) -> House:
        """поиск дома по его айди, возвращает дом или None"""

    @abstractmethod
    async def add_house(self, house: House) -> House:
        """создание дома"""

    @abstractmethod
    async def get_houses(self, limit: int, offset: int, name: str, address: str) -> list:
        """вывод списка домов в флрмате пагинации с фильтрами по имени и адресу"""

    @abstractmethod
    async def delete_house(self, id: UUID) -> None:
        """удаление дома по айди"""

    @abstractmethod
    async def update_house(self, house: House) -> House:
        """изменение дома"""
