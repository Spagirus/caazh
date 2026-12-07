from dataclasses import dataclass, field
from datetime import datetime
from uuid import UUID, uuid4
from zoneinfo import ZoneInfo


@dataclass
class House:
    name: str
    address: str
    created_at: datetime = field(default_factory=lambda: datetime.now(ZoneInfo("Europe/Moscow")))
    id: UUID = field(default_factory=uuid4)
