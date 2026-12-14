from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from src.domain.exceptions import InvalidPlaceNumberError


MAX_NUM_PLACE = 8


@dataclass
class Place:
    id: UUID
    flat_id: UUID
    num_place: int
    user_uuid: UUID | None = None
    settled_at: datetime | None = None

    def __post_init__(self) -> None:
        if not (1 <= self.num_place <= MAX_NUM_PLACE):
            raise InvalidPlaceNumberError(f"номер места должен быть от 1 до {MAX_NUM_PLACE}")

