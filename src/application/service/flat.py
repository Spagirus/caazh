from src.application.interfaces.flat import FlatRepository
from src.application.interfaces.house import HouseRepository
from src.application.interfaces.id_gen import Uuid7Generator
from uuid import UUID
from src.application.dto.flat import ConfigItemDTO, FlatResultDTO
from src.application.exceptions import NotFoundError, InvalidGenerateError


class FlatService:
    def __init__(self, flat_repository: FlatRepository, house_repository: HouseRepository, id_generator: Uuid7Generator):
        self.flat_repository = flat_repository
        self.house_repository = house_repository
        self.id_generator = id_generator

    async def generate_flats(self, house_id: UUID, config: list[ConfigItemDTO]) -> FlatResultDTO:
        if await self.flat_repository.check_flats_in_house(house_id=house_id) is None:
            raise NotFoundError("дом с данным id не найден")
        if await self.flat_repository.check_flats_in_house(house_id=house_id) is True:
            raise InvalidGenerateError("в доме уже сгенерированы квартиры")


        for item in config:







