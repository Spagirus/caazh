from datetime import datetime
from uuid import UUID

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.infrastructure.db import Base
from src.infrastructure.models.flat import FlatModel


class PlaceModel(Base):
    __tablename__ = "places"

    id: Mapped[UUID] = mapped_column(primary_key=True, nullable=False)
    flat_id: Mapped[int] = mapped_column(ForeignKey("flats.id"), nullable=False)
    user_uuid: Mapped[UUID] = mapped_column(unique=True)
    place_num: Mapped[UUID] = mapped_column(nullable=False)
    settled_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    flat: Mapped[FlatModel] = relationship(back_populates="flats", cascade="all, delete-orphan", passive_delete=True)

    __table_args__ = (
        UniqueConstraint("flat_id", "place_num", name="unique_place_num"),
        CheckConstraint("place_num >= 1", name="place_num_positive")
    )
