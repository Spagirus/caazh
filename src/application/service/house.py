from uuid import UUID

from src.application.dto.house import CreateHouseDTO, HouseDTO, ListHouseDTO, UpdateHouseDTO
from src.application.exceptions import HouseNotEmptyError, NotFoundError
from src.application.interfaces.house import House, HouseRepository
from src.application.interfaces.id_gen import Uuid7Generator


class HouseService:

    def __init__(self, house_repository: HouseRepository, uuid_generator: Uuid7Generator) -> None:
        self.house_repository = house_repository
        self.uuid_generator = uuid_generator

    async def create_house(self, dto: CreateHouseDTO) -> HouseDTO:
        uuid = self.uuid_generator()
        _obj = House(uuid, name=dto.name, address=dto.address)
        await self.house_repository.add_house(_obj)
        return HouseDTO(id=_obj.id, name=dto.name, address=dto.address, created_at=_obj.created_at)

    async def get_house_by_id(self, house_id: UUID) -> HouseDTO:
        _obj = await self.house_repository.search_by_id(house_id)
        if not isinstance(_obj, House):
            raise NotFoundError("Дом с данным ID не найден")
        return HouseDTO(id=_obj.id, name=_obj.name, address=_obj.address, created_at=_obj.created_at)

    async def update_house(self, house_id: UUID, dto: UpdateHouseDTO) -> HouseDTO:
        _obj = await self.house_repository.search_by_id(house_id)
        if not isinstance(_obj, House):
            raise NotFoundError("Дом с данным ID не найден")
        if dto.name is not None:
            _obj.name = dto.name
        if dto.address is not None:
            _obj.address = dto.address
        await self.house_repository.update_house(_obj)
        return HouseDTO(id=_obj.id, name=_obj.name, address=_obj.address, created_at=_obj.created_at)

    async def delete_house(self, house_id: UUID) -> None:
        _obj = await self.house_repository.search_by_id(house_id)
        if not isinstance(_obj, House):
            raise NotFoundError("Дом с данным ID не найден")
        if await self.house_repository.check_user_for_house(house_id) is not None:
            raise HouseNotEmptyError("Нельзя удалить дом с уже заселёнными сотрудниками")
        await self.house_repository.delete_house(house_id)

    async def get_list_houses(self, limit: int, offset: int, name: str | None, address: str | None) -> ListHouseDTO:
        houses_models = await self.house_repository.get_houses(limit=limit, offset=offset, name=name, address=address)
        items = [HouseDTO(
            id=model.id,
            name=model.name,
            address=model.address,
            created_at=model.created_at
        ) for model in houses_models[0]]
        return ListHouseDTO(items=items, total=houses_models[1], limit=limit, offset=offset)

