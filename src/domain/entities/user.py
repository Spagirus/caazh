from dataclasses import dataclass
from uuid import UUID

from src.domain.enums import Grade
from src.domain.exceptions import UserGradeError, UserStudentError


@dataclass
class User:
    uuid: UUID
    first_name: str
    last_name: str
    patronymic: str
    is_student: bool
    age: int
    department: str
    grade: str | None

    def check_valid_user(self) -> Grade:

        if self.is_student is True:
            raise UserStudentError("Заселение студентов недоступно")
        if self.grade is None:
            raise UserGradeError("У сотрудника нет грейда для заселения")
        try:
            grade = Grade(self.grade.strip().lower())
        except ValueError:
            raise UserGradeError("Неизвестный грейд сотрудника")

        return grade

