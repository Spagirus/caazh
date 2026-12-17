from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class UserDTO:
    uuid: UUID
    first_name: str
    last_name: str
    patronymic: str
    is_student: bool
    age: int
    department: str
    grade: str | None


@dataclass(frozen=True)
class ListUsersDTO:
    items: list[UserDTO]
    total: int
    limit: int
    offset: int
