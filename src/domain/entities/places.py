from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from src.domain.exception import InvalidPlaceNumberError


MAX_NUM_PLACE = 8


@dataclass
class Place:
    id: UUID
    flat_id: UUID
    num_place: int
    user_uuid: UUID
    settled_at: datetime

    def __post_init__(self):
        if self.num_place < MAX_NUM_PLACE:
            raise InvalidPlaceNumberError("Слишком большой номер")

