from typing import Annotated
from uuid import UUID

from dishka.integrations.fastapi import DishkaRoute, FromDishka
from fastapi import APIRouter, Query, status

from src.application.dto.flat import ConfigItemDTO
from src.application.service.flat import FlatService
from src.domain.enums import Grade
from src.presentation.schemas.flat import FlatResponse, FlatsResponse, GenerateFlats, GenerateFlatsResponse


router = APIRouter(tags=["flats"], route_class=DishkaRoute)


@router.post("/house/{house_id}/flats/generate", status_code=status.HTTP_201_CREATED)
async def create_flats(house_id: UUID, schema: GenerateFlats, service: FromDishka[FlatService],) -> GenerateFlatsResponse:
    config = [ConfigItemDTO(floor=item.floor, grade=item.grade, count=item.count) for item in schema.config]
    result = await service.generate_flats(house_id=house_id, config=config)
    return GenerateFlatsResponse.model_validate(result)




@router.get("/flats/available", status_code=status.HTTP_200_OK)
async def get_flats(
    service: FromDishka[FlatService], house_id: UUID | None = None, grade: Grade | None = None, limit: Annotated[int, Query(ge=1, le=100)] = 20, offset: Annotated[int, Query(ge=0)] = 0,) -> FlatsResponse:
    dto = await service.get_flats(limit=limit, offset=offset, house_id=house_id, grade=grade)
    items = [FlatResponse.model_validate(i) for i in dto.items]
    return FlatsResponse(items=items, total=dto.total, limit=dto.limit, offset=dto.offset)

