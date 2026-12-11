from abc import abstractmethod
from typing import Protocol
from uuid import uuid7


class IdGenerator(Protocol):
    @abstractmethod
    def generate(self) -> str: ...


class UUIDIdGenerator(IdGenerator):
    def generate(self) -> str:
        return str(uuid7())
