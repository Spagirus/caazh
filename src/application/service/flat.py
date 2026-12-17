from uuid import UUID

from src.domain.exceptions import InvalidFloorError
from src.application.dto.flat import ConfigItemDTO, FlatResultDTO, ListFlatsDTO
from src.application.exceptions import InvalidGenerateError, NotFoundError
from src.application.interfaces.flat import FlatRepository
from src.application.interfaces.id_gen import Uuid7Generator
from src.domain.entities.flat import Flat
from src.domain.entities.place import Place
from src.domain.enums import NUMBER_OF_PLACES_BY_GRADE, Grade


class FlatService:
    def __init__(self, flat_repository: FlatRepository,id_generator: Uuid7Generator):
        self.flat_repository = flat_repository
        self.id_generator = id_generator

    async def generate_flats(self, house_id: UUID, config: list[ConfigItemDTO]) -> FlatResultDTO:
        house_status = await self.flat_repository.check_flats_in_house(house_id=house_id)
        if house_status is None:
            raise NotFoundError("дом с данным id не найден")

        if house_status is False:
            raise InvalidGenerateError("в доме уже сгенерированы квартиры")

        numbers_flat = {
            1: 100,
            2: 200,
            3: 300,
            4: 400,
            5: 500
        }
        flats: list[Flat] = []
        seen: set[tuple[int, Grade]] = set()
        for item in config:
            if item.floor not in numbers_flat:
                raise InvalidFloorError("этаж должен быть 1-5")
            if(item.floor, item.grade) in seen:
                raise InvalidGenerateError(
                "запись повторяется"
            )
            seen.add((item.floor, item.grade))
            place_count = NUMBER_OF_PLACES_BY_GRADE[item.grade]

            for _ in range(item.count):
                numbers_flat[item.floor] += 1
                number = numbers_flat[item.floor]

                flat_id = self.id_generator()

                places = [
                    Place(id=self.id_generator(), flat_id=flat_id, num_place=place_num)
                    for place_num in range(1, place_count + 1)
                ]

                flat = Flat(
                    id=flat_id,
                    house_id=house_id,
                    grade=item.grade,
                    floor=item.floor,
                    number=number,
                    places=places
                )
                flats.append(flat)
        await self.flat_repository.create_flats(flats)
        return FlatResultDTO(house_id=house_id, flats_created=len(flats))

    async def get_flats(self, limit: int, offset: int, house_id: UUID | None = None, grade: Grade | None = None) -> ListFlatsDTO:
        items, total = await self.flat_repository.get_flats(limit, offset, house_id, grade)
        return ListFlatsDTO(items, total, limit, offset)



