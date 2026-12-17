from uuid import UUID

from pydantic import Field

from src.domain.enums import Grade
from src.presentation.schemas.base_schemas import BaseInput, BaseOutput


class FlatConfigItem(BaseInput):
    floor: int = Field(ge=1, le=5)
    grade: Grade
    count: int = Field(gt=0)


class GenerateFlats(BaseInput):
    config: list[FlatConfigItem] = Field(min_length=1)


class GenerateFlatsResponse(BaseOutput):
    house_id: UUID
    flats_created: int


class PlaceResponse(BaseOutput):
    id: UUID
    place_num: int


class FlatResponse(BaseOutput):
    id: UUID
    house_id: UUID
    house_name: str
    house_address: str
    floor: int
    number: int
    grade: Grade
    places: list[PlaceResponse]


class FlatsResponse(BaseOutput):
    items: list[FlatResponse]
    total: int
    limit: int
    offset: int

