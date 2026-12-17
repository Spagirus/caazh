from typing import Annotated
from uuid import UUID

from dishka.integrations.fastapi import DishkaRoute, FromDishka
from fastapi import APIRouter, Query, status

from src.application.dto.house import CreateHouseDTO, UpdateHouseDTO
from src.application.service.house import HouseService
from src.presentation.schemas.house import CreateHouse, HouseResponse, HousesResponse, UpdateHouse


router = APIRouter( prefix="/house", tags=["house"], route_class=DishkaRoute)


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_house(service: FromDishka[HouseService], schema: CreateHouse) -> HouseResponse:
    dto = CreateHouseDTO(name=schema.name, address=schema.address)
    house = await service.create_house(dto)
    return HouseResponse.model_validate(house)


@router.get("/{house_id}",status_code=status.HTTP_200_OK)
async def get_house(house_id: UUID, service: FromDishka[HouseService]) -> HouseResponse:
    house = await service.get_house_by_id(house_id)
    return HouseResponse.model_validate(house)


@router.patch("/{house_id}",status_code=status.HTTP_200_OK)
async def update_house(house_id: UUID, service: FromDishka[HouseService], schema: UpdateHouse) -> HouseResponse:
    dto = UpdateHouseDTO(name=schema.name, address=schema.address)
    house = await service.update_house(house_id, dto)
    return HouseResponse.model_validate(house)


@router.delete("/{house_id}",status_code=status.HTTP_204_NO_CONTENT)
async def delete_house(house_id: UUID, service: FromDishka[HouseService]) -> None:
    await service.delete_house(house_id)


@router.get("", status_code=status.HTTP_200_OK)
async def get_list_houses(service: FromDishka[HouseService], name: str | None = None, address: str | None = None, limit :Annotated[int, Query(ge=1, le=100)] = 20, offset: Annotated[int, Query(ge=0)] = 0) -> HousesResponse:
    dto = await service.get_list_houses(limit=limit, offset=offset, name=name, address=address)
    items = [HouseResponse.model_validate(i) for i in dto.items]
    return HousesResponse(items=items, total=dto.total, limit=dto.limit, offset=dto.offset)

