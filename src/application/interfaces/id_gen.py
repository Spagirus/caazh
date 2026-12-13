from typing import Protocol
from uuid import UUID


class Uuid7Generator(Protocol):
    def __call__(self) -> UUID:
        """интерфейс для генератора uuid7, т.к в domain нельзя использовать внеш библиотеки"""
