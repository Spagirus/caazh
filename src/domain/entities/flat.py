from dataclasses import dataclass
from uuid import UUID

from src.domain.enums import Grade
from src.domain.exceptions import InvalidFlatNumberError, InvalidFloorError, UnacceptableFloorError


MAX_FLOOR = 5

GRADE_FOR_FLOOR = {
    1: (Grade.MS,),
    2: (Grade.MS, Grade.C),
    3: (Grade.C,),
    4: (Grade.VS,),
    5: (Grade.GS,)
}


@dataclass
class Flat:
    id: UUID
    house_id: UUID
    grade: Grade
    floor: int
    number: int

    def __post_init__(self) -> None:
        if self.floor > MAX_FLOOR or self.floor < 1:
            raise InvalidFloorError(f"этаж должен быть 1-5, вы ввели - {self.floor}")

        min_number = self.floor * 100
        max_number = min_number + 99

        if not (min_number <= self.number <= max_number):
            raise InvalidFlatNumberError("номер квартиры должен соответствовать этажу")

        available_grade_for_the_floor = GRADE_FOR_FLOOR[self.floor]
        if self.grade not in available_grade_for_the_floor:
            raise UnacceptableFloorError(f"грейд {self.grade} не может быть на {self.floor} этаже")

