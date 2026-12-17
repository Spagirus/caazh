from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from src.domain.enums import Grade


@dataclass(frozen=True)
class PlaceInfoDTO:
    place_id: UUID
    place_num: int
    user_uuid: UUID | None
    settled_at: datetime | None
    flat_id: UUID
    flat_floor: int
    flat_number: int
    grade: Grade
    house_id: UUID
    house_name: str
    house_address: str
    total_places: int
    occupied_places: int


@dataclass(frozen=True)
class SettlementDTO:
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

@dataclass(frozen=True)
class ListSettlementsDTO:
    items: list[SettlementDTO]
    total: int
    limit: int
    offset: int
