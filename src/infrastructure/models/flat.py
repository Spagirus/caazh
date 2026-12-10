from uuid import UUID

from sqlalchemy import CheckConstraint, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.domain.enums import Grade
from src.infrastructure.db import Base
from src.infrastructure.models.house import HouseModel
from src.infrastructure.models.place import PlaceModel


class FlatModel(Base):
    __tablename__ = "flats"

    id: Mapped[UUID] = mapped_column(primary_key=True, nullable=False)
    house_id: Mapped[UUID] = mapped_column(ForeignKey("houses.id",ondelete="CASCADE", nullable=False))
    grade: Mapped[Grade] = mapped_column(nullable=False)
    floor: Mapped[int] = mapped_column(nullable=False)
    number: Mapped[int] = mapped_column(nullable=False)
    houses: Mapped[HouseModel] = relationship(back_populates="flats", cascade="all, delete-orphan", passive_delete=True)
    places: Mapped[list[PlaceModel]] = relationship(back_populates="place", cascade="all, delete-orphan", passive_delete=True)

    __table_args__ = (
        UniqueConstraint("house_id", "number", name="check_unique_number"),
        CheckConstraint("floor BETWEEN 1 AND 5", name="floor_check"),
        CheckConstraint("(grade = 'ms' AND floor IN (1,2)) OR (grade = 'c' AND floor IN (2,3)) OR"
                        "(grade = 'vs' AND floor = 4) OR (grade = 'gs' AND floor = 5)", name="check_grade_for_floor"),
        CheckConstraint("number BETWEEN floor * 100 AND floor * 100 + 99", name="check_number")
    )
