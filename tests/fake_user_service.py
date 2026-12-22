import asyncio

import pytest

from task_manager_project.shared.exceptions import DomainError
from task_manager_project.user.user_service import UserService


class FakeUserRepository:
    def __init__(self):
        self.users = {}

    async def add(self, user):
        self.users[user.name] = user

    async def find_by_name(self, name: str):
        return self.users.get(name)

    async def find_by_id(self, user_id: str):
        for user in self.users.values():
            if user.id == user_id:
                return user
        return None


class FakeHasher:
    def hash(self, password: str) -> str:
        return f"hashed:{password}"

    def verify(self, password: str, hashed_password: str) -> bool:
        return self.hash(password) == hashed_password


class FakeIdGenerator:
    def __init__(self) -> None:
        self._counter = 0

    def generate(self) -> str:
        self._counter += 1
        return f"id-{self._counter}"


def test_register_success():
    repo = FakeUserRepository()
    service = UserService(
        hasher=FakeHasher(),
        user_repository=repo,
        id_generator=FakeIdGenerator(),
    )
    user = asyncio.run(service.register(name="alex", password="123"))

    assert user.id == "id-1"
    assert user.name == "alex"


def test_register_duplicate_raises():
    repo = FakeUserRepository()
    service = UserService(
        hasher=FakeHasher(),
        user_repository=repo,
        id_generator=FakeIdGenerator(),
    )

    asyncio.run(service.register(name="alex", password="123"))

    with pytest.raises(DomainError):
        asyncio.run(service.register(name="alex", password="123"))
