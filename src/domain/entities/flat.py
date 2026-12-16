from dataclasses import dataclass
from uuid import UUID

from src.domain.entities.place import Place
from src.domain.enums import GRADE_FOR_FLOOR, NUMBER_OF_PLACES_BY_GRADE, Grade
from src.domain.exceptions import InvalidFlatNumberError, InvalidFloorError, InvalidPlaceError, UnacceptableFloorError


MAX_FLOOR = 5


@dataclass
class Flat:
    id: UUID
    house_id: UUID
    grade: Grade
    floor: int
    number: int
    places: list[Place]

    def __post_init__(self) -> None:
        if self.floor > MAX_FLOOR or self.floor < 1:
            raise InvalidFloorError(f"этаж должен быть 1-5, вы ввели - {self.floor}")

        min_number = self.floor * 100 + 1
        max_number = min_number + 98

        if not (min_number <= self.number <= max_number):
            raise InvalidFlatNumberError("номер квартиры должен соответствовать этажу")

        available_grade_for_the_floor = GRADE_FOR_FLOOR[self.floor]
        if self.grade not in available_grade_for_the_floor:
            raise UnacceptableFloorError(f"грейд {self.grade} не может быть на {self.floor} этаже")

        if len(self.places) > NUMBER_OF_PLACES_BY_GRADE[self.grade]:
            raise InvalidPlaceError("превышено количество мест в квартире")
