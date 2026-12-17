from datetime import datetime
from uuid import UUID

from src.domain.enums import Grade
from src.presentation.schemas.base_schemas import BaseInput, BaseOutput


class ManualSettle(BaseInput):
    user_uuid: UUID
    place_id: UUID


class AutoSettle(BaseInput):
    user_uuid: UUID
    house_id: UUID | None = None


class SettlementResponse(BaseOutput):
    place_id: UUID
    place_num: int
    flat_id: UUID
    flat_number: int
    grade: Grade
    house_id: UUID
    house_name: str
    house_address: str
    user_uuid: UUID
    settled_at: datetime


class SettlementsResponse(BaseOutput):
    items: list[SettlementResponse]
    total: int
    limit: int
    offset: int
