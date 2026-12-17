from typing import Annotated
from uuid import UUID

from dishka.integrations.fastapi import DishkaRoute, FromDishka
from fastapi import APIRouter, Query, status

from src.application.service.settlement import SettlementService
from src.presentation.schemas.settlement import (
    AutoSettle,
    ManualSettle,
    SettlementResponse,
    SettlementsResponse,
)


router = APIRouter(prefix="/settlement", tags=["settlement"], route_class=DishkaRoute)

@router.post("/manual", status_code=status.HTTP_201_CREATED)
async def manual_settle(schema: ManualSettle, service: FromDishka[SettlementService]) -> SettlementResponse:
    dto = await service.manual_settled(user_uuid=schema.user_uuid, place_id=schema.place_id)
    return SettlementResponse.model_validate(dto)

@router.post("/auto", status_code=status.HTTP_201_CREATED)
async def auto_settle(schema: AutoSettle, service: FromDishka[SettlementService]) -> SettlementResponse:
    dto = await service.settle_auto(user_id=schema.user_uuid, house_id=schema.house_id)
    return SettlementResponse.model_validate(dto)

@router.get("", status_code=status.HTTP_200_OK)
async def get_settlements(
        service: FromDishka[SettlementService],
        house_id: UUID | None = None,
        flat_id: UUID | None = None,
        user_uuid: UUID | None = None,
        limit: Annotated[int, Query(ge=1, le=100)] = 20,
        offset: Annotated[int, Query(ge=0)] = 0,
) -> SettlementsResponse:
    dto = await service.get_settlement(
        limit=limit,
        offset=offset,
        house_id=house_id,
        flat_id=flat_id,
        user_uuid=user_uuid,
    )
    items = [SettlementResponse.model_validate(i) for i in dto.items]
    return SettlementsResponse(items=items, total=dto.total, limit=dto.limit, offset=dto.offset)
