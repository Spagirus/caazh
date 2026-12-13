from uuid import UUID

from dishka.integrations.fastapi import DishkaRoute, FromDishka
from fastapi import APIRouter, status

from src.application.dto.house import CreateHouseDTO
from src.application.service.house import HouseService
from src.presentation.schemas.house import CreateHouse, HouseResponse


router = APIRouter( prefix="/house", tags=["house"], route_class=DishkaRoute)

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_house(service: FromDishka[HouseService], schema: CreateHouse) -> HouseResponse:
    dto = CreateHouseDTO(name=schema.name, address=schema.address)
    house = await service.create_house(dto)
    return HouseResponse.model_validate(house)

@router.get("/{house_id}",status_code=status.HTTP_200_OK)
async def get_house(house_id: UUID, service: FromDishka[HouseService]) -> HouseResponse:
    house = await service.get_house_by_id(house_id)
    return HouseResponse.model_validate(house)
