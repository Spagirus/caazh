from dataclasses import dataclass, field
from datetime import datetime
from uuid import UUID
from zoneinfo import ZoneInfo


@dataclass
class House:
    id: UUID
    name: str
    address: str
    created_at: datetime = field(default_factory=lambda: datetime.now(ZoneInfo("Europe/Moscow")))
