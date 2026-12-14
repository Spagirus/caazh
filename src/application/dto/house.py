from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass(frozen=True)
class CreateHouseDTO:
    name: str
    address: str


@dataclass(frozen=True)
class UpdateHouseDTO:
    name: str | None = None
    address: str | None = None


@dataclass(frozen=True)
class HouseDTO:
    id: UUID
    name: str
    address: str
    created_at: datetime


@dataclass(frozen=True)
class ListHouseDTO:
    items: list[HouseDTO]
    total: int
    limit: int
    offset: int
