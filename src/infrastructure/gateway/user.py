import httpx
from httpx import AsyncClient
from src.infrastructure.gateway.dto import UserSpecializationDTO, UserDTO
from src.domain.exceptions import InvalidKeyError, NotFoundError
from uuid import UUID


class UserGateway:
    def __init__(self, client: AsyncClient):
        self._client = client

    @staticmethod
    def check_status(response: httpx.Response) -> None:
        if response.status_code == 401:
            raise InvalidKeyError("неверный ключ")
        if response.status_code == 404:
            raise NotFoundError("пользователь с данным id не найден")

    async def get_user(self, id: UUID):
        response = await self._client.get(f"/users/{id}")

