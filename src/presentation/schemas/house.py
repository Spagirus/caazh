from datetime import datetime
from uuid import UUID

from pydantic import Field

from src.presentation.schemas.base_schemas import BaseInput, BaseOutput


class CreateHouse(BaseInput):
    name: str = Field(min_length=1, max_length=255)
    address: str = Field(min_length=1, max_length=230)

class UpdateHouse(BaseInput):
    name: str | None = Field(default=None, min_length=1, max_length=255)
    address: str | None = Field(default=None, min_length=1, max_length=230)

class HouseResponse(BaseOutput):
    house_id: UUID
    name: str
    address: str
    created_at: datetime

class HousesResponse(BaseOutput):
    items: list[HouseResponse]
    total: int
    limit: int
    offset: int
