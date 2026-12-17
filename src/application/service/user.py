from uuid import UUID

from src.application.dto.user import ListUsersDTO, UserDTO
from src.application.exceptions import NotFoundError
from src.application.interfaces.user import UserGateway
from src.domain.entities.user import User
from src.domain.enums import Grade


class UserService:
    def __init__(self, user_gateway: UserGateway) -> None:
        self._user_gateway = user_gateway

    @staticmethod
    def _to_dto(user: User) -> UserDTO:
        return UserDTO(
            uuid=user.uuid,
            first_name=user.first_name,
            last_name=user.last_name,
            patronymic=user.patronymic,
            is_student=user.is_student,
            age=user.age,
            department=user.department,
            grade=user.grade,
        )

    async def get_user(self, user_id: UUID) -> UserDTO:
        user = await self._user_gateway.get_user(user_id)
        if user is None:
            raise NotFoundError("Сотрудник с данным ID не найден")
        return self._to_dto(user)

    async def get_users(self, limit: int, offset: int, search: str | None = None, grade: Grade | None = None, is_student: bool | None = None) -> ListUsersDTO:
        users = await self._user_gateway.get_list_users(search=search)

        if is_student is not None:
            users = [user for user in users if user.is_student == is_student]
        if grade is not None:
            users = [user for user in users if user.grade == grade.value]
        users.sort(key=lambda u: (u.last_name, u.first_name, u.uuid))

        total = len(users)
        page = users[offset: offset + limit]
        items = [self._to_dto(user) for user in page]

        return ListUsersDTO(items=items, total=total, limit=limit, offset=offset)
