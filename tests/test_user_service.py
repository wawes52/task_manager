import asyncio

import pytest

from task_manager_project.shared.exceptions import DomainError
from task_manager_project.user.user_service import UserService
from tests.fake_user_service import (
    FakeHasher,
    FakeIdGenerator,
    FakeUserRepository,
)


def make_service() -> tuple[UserService, FakeUserRepository]:
    repo = FakeUserRepository()
    hasher = FakeHasher()
    id_gen = FakeIdGenerator()
    service = UserService(
        user_repository=repo,
        hasher=hasher,
        id_generator=id_gen,
    )
    return service, repo


def test_register_creates_and_saves_user() -> None:
    service, repo = make_service()

    user = asyncio.run(service.register(name="alexi", password="secret12"))
    saved = asyncio.run(repo.find_by_name("alexi"))

    assert user.id == "id-1"
    assert user.name == "alexi"
    assert user.hashed_password == "hashed:secret12"
    assert saved is user


def test_register_duplicate_name_raises_error() -> None:
    service, _ = make_service()
    asyncio.run(service.register(name="alexi", password="secret12"))

    with pytest.raises(DomainError):
        asyncio.run(
            service.register(name="alexi", password="other_password12")
        )


def test_login_with_valid_credentials_returns_user() -> None:
    service, _ = make_service()
    registered = asyncio.run(
        service.register(name="alexi", password="secret12")
    )

    logged_in = asyncio.run(service.login(name="alexi", password="secret12"))

    assert logged_in is registered


def test_login_with_wrong_password_raises_error() -> None:
    service, _ = make_service()
    asyncio.run(service.register(name="alexi", password="secret12"))

    with pytest.raises(DomainError):
        asyncio.run(service.login(name="alexi", password="wrong_password12"))


def test_login_unknown_user_raises_error() -> None:
    service, _ = make_service()

    with pytest.raises(DomainError):
        asyncio.run(service.login(name="ghost_user", password="secret12"))
