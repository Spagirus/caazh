from uuid import UUID

from src.presentation.schemas.base_schemas import BaseOutput


class UserResponse(BaseOutput):
    uuid: UUID
    first_name: str
    last_name: str
    patronymic: str
    is_student: bool
    age: int
    department: str
    grade: str | None


class UsersList(BaseOutput):
    items: list[UserResponse]
    total: int
    limit: int
    offset: int
