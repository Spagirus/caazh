"""модель с бдешкой"""

from typing import Any

from sqlalchemy import Engine, Enum, MetaData, event
from sqlalchemy.orm import DeclarativeBase

from src.domain.enums import Grade


@event.listens_for(Engine, "connect")
def enable_sqlite_fk(dbapi_connection: Any, connection_record: Any) -> None:
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.execute("PRAGMA journal_mode=WAL")
    cursor.execute("PRAGMA busy_timeout=5000")
    cursor.close()

NAMING_CONVENTION = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}
def enum_values(enum_cls: type[Grade]) -> list[str]:
    return [item.value for item in enum_cls]

class Base(DeclarativeBase):
    metadata = MetaData(naming_convention=NAMING_CONVENTION)
    type_annotation_map = {
        Grade: Enum(Grade, values_callable=enum_values),
    }
