from abc import ABC, abstractmethod
from uuid import UUID

from src.domain.entities.user import User


class UserGateway(ABC):
    @abstractmethod
    async def get_user(self, user_id: UUID) -> User | None:
        """ищет юзера из platform по id, возвращает None, если не нашел"""
    @abstractmethod
    async def get_list_users(self, search: str | None = None) -> list[User]:
        """возвращает список всех пользователей"""

