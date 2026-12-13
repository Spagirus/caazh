from uuid import UUID

import httpx
from httpx import AsyncClient

from src.application.exceptions import InvalidKeyError, PlatformError
from src.application.interfaces.user import UserGateway
from src.domain.entities.user import User
from src.infrastructure.gateway.dto import UserDTO


class UserGatewayImpl(UserGateway):
    def __init__(self, client: AsyncClient):
        self._client = client

    @staticmethod
    def check_status(response: httpx.Response) -> None:
        if response.status_code == 401:
            raise InvalidKeyError("неверный ключ")
        if response.status_code != 200:
            raise PlatformError(f"ошибка Platform {response.status_code}")

    @staticmethod
    def _to_domain(model: UserDTO) -> User:
        return User(
            uuid=model.uuid,
            first_name=model.first_name,
            last_name=model.last_name,
            patronymic=model.patronymic,
            is_student=model.is_student,
            age=model.age,
            department=model.department,
            grade=model.grade
        )


    async def get_user(self, user_id: UUID) -> User | None:
        try:
            response = await self._client.get(f"/users/{user_id}")
        except httpx.HTTPStatusError:
            raise PlatformError("не удалось подключиться")
        if response.status_code == 404:
            return None
        self.check_status(response)
        return self._to_domain(UserDTO(**response.json()))

    async def get_list_users(self, search: str | None = None) -> list[User]:
        params = { "search": search.strip()} if search else None
        try:
            response = await self._client.get("/users", params=params)
        except httpx.HTTPError:
            raise PlatformError("не удалось подключиться")
        self.check_status(response)
        dto = [UserDTO.model_validate(i) for i in response.json()]
        return [self._to_domain(d) for d in dto]



