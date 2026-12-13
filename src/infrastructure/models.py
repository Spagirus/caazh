from datetime import datetime
from uuid import UUID

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, UniqueConstraint, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.domain.enums import Grade
from src.infrastructure.db import Base


class HouseModel(Base):
    __tablename__ = "houses"

    id: Mapped[UUID] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    address: Mapped[str] = mapped_column(String(230), nullable=False, unique=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    flats: Mapped[list['FlatModel']] = relationship(back_populates="house", cascade="all, delete-orphan", passive_deletes=True)

class FlatModel(Base):
    __tablename__ = "flats"

    id: Mapped[UUID] = mapped_column(primary_key=True, nullable=False)
    house_id: Mapped[UUID] = mapped_column(ForeignKey("houses.id",ondelete="CASCADE"),nullable=False)
    grade: Mapped[Grade] = mapped_column(nullable=False)
    floor: Mapped[int] = mapped_column(nullable=False)
    number: Mapped[int] = mapped_column(nullable=False)
    houses: Mapped['HouseModel'] = relationship(back_populates="flats", cascade="all, delete-orphan", passive_deletes=True)
    places: Mapped[list['PlaceModel']] = relationship(back_populates="flat", cascade="all, delete-orphan", passive_deletes=True)

    __table_args__ = (
        UniqueConstraint("house_id", "number", name="check_unique_number"),
        CheckConstraint("floor BETWEEN 1 AND 5", name="floor_check"),
        CheckConstraint("(grade = 'ms' AND floor IN (1,2)) OR (grade = 'c' AND floor IN (2,3)) OR"
                        "(grade = 'vs' AND floor = 4) OR (grade = 'gs' AND floor = 5)", name="check_grade_for_floor"),
        CheckConstraint("number BETWEEN floor * 100 AND floor * 100 + 99", name="check_number")
    )

class PlaceModel(Base):
    __tablename__ = "places"

    id: Mapped[UUID] = mapped_column(primary_key=True, nullable=False)
    flat_id: Mapped[int] = mapped_column(ForeignKey("flats.id"), nullable=False)
    user_uuid: Mapped[UUID] = mapped_column(unique=True)
    place_num: Mapped[UUID] = mapped_column(nullable=False)
    settled_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    flat: Mapped['FlatModel'] = relationship(back_populates="places", cascade="all, delete-orphan", passive_deletes=True)

    __table_args__ = (
        UniqueConstraint("flat_id", "place_num", name="unique_place_num"),
        CheckConstraint("place_num >= 1", name="place_num_positive")
    )
