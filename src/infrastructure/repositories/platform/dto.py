from uuid import UUID

from pydantic import BaseModel


class UserSpecializationDTO(BaseModel):
    id: int
    name: str


class UserDTO(BaseModel):
    uuid: UUID
    hrp_uuid: UUID
    max_id: int
    chat_id: int
    first_name: str
    last_name: str
    patronymic: str
    is_student: bool
    age: int
    course: int
    specialization: UserSpecializationDTO | None =None
    department: str
    grade: str | None = None
