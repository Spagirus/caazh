from datetime import datetime
from uuid import UUID

from sqlalchemy import DateTime, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.infrastructure.db import Base
from src.infrastructure.models.flat import FlatModel


class HouseModel(Base):
    __tablename__ = "houses"

    id: Mapped[UUID] = mapped_column(primary_key=True, ondelete="CASCADE", nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    address: Mapped[str] = mapped_column(String(230), nullable=False, unique=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    flats: Mapped[list[FlatModel]] = relationship(back_populates="house", cascade="all, delete-orphan", passive_delete=True)


