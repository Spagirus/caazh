from dataclasses import dataclass
from uuid import UUID

from src.domain.enums import Grade


@dataclass(frozen=True)
class ConfigItemDTO:
    floor: int
    grade: Grade
    count: int


@dataclass(frozen=True)
class PlaceDTO:
    id: UUID
    place_num: int


@dataclass(frozen=True)
class FlatDTO:
    id: UUID
    house_id: UUID
    house_name: str
    house_address: str
    floor: int
    number: int
    grade: Grade
    places: list[PlaceDTO]


@dataclass(frozen=True)
class ListFlatsDTO:
    items: list[FlatDTO]
    total: int
    limit: int
    offset: int


@dataclass(frozen=True)
class FlatResultDTO:
    house_id: UUID
    flats_created: int
