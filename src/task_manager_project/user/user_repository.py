from abc import abstractmethod
from typing import Protocol

from task_manager_project.user.user import User


class UserRepository(Protocol):
    @abstractmethod
    async def add(self, user: User) -> None: ...

    @abstractmethod
    async def find_by_name(self, name: str) -> User | None: ...


class InMemoryUserRepository(UserRepository):
    def __init__(self) -> None:
        self.users: dict[str, User] = {}

    async def add(self, user: User) -> None:
        self.users[user.id] = user

    async def find_by_name(self, name: str) -> User | None:
        for user in self.users.values():
            if name == user.name:
                return user
        return None
