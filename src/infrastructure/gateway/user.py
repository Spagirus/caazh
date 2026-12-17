from uuid import UUID

import httpx
from httpx import AsyncClient
from pydantic import ValidationError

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
        except httpx.HTTPError as exc:
            raise PlatformError(f"не удалось подключиться: {type(exc).__name__}")
        if response.status_code == 404:
            return None
        self.check_status(response)
        try:
            dto = UserDTO.model_validate(response.json())
        except (ValueError, ValidationError) as exc:
            raise PlatformError("Некорректный формат ответа") from exc
        return self._to_domain(dto)

    async def get_list_users(self, search: str | None = None) -> list[User]:
        cleaned = search.strip() if search is not None else ""
        params = {"search": cleaned} if cleaned else None
        try:
            response = await self._client.get("/users", params=params)
        except httpx.HTTPError as exc:
            raise PlatformError(f"не удалось подключиться: {type(exc).__name__}")
        self.check_status(response)
        try:
            raw_items = response.json()
            dto = [UserDTO.model_validate(i) for i in raw_items]
        except (ValueError, TypeError, ValidationError) as exc:
            raise PlatformError("Некорректный формат ответа") from exc
        return [self._to_domain(d) for d in dto]



