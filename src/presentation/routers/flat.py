from uuid import UUID

from src.application.dto.flat import ConfigItemDTO
from dishka.integrations.fastapi import FromDishka, DishkaRoute
from fastapi import APIRouter
from fastapi import status
from src.application.service.flat import FlatService
from src.presentation.schemas.flat import GenerateFlats, GenerateFlatsResponse
router = APIRouter(tags=["flats"], route_class=DishkaRoute)


@router.post("/house/{house_id}/flats/generate", status_code=status.HTTP_201_CREATED)
async def create_flats(house_id: UUID, config: GenerateFlats, service=FromDishka[FlatService]) -> GenerateFlatsResponse:
    config = [ConfigItemDTO(floor=item.floor, grade=item.grade, count=item.count) for item in config.config]
    result = await service.generate_flats(house_id=house_id, config=config)


