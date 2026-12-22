import asyncio

import pytest

from task_manager_project.shared.exceptions import DomainError
from task_manager_project.task.task_service import TaskService
from tests.fake_task_service import FakeTaskRepository
from tests.fake_user_service import FakeIdGenerator


def make_service() -> tuple[TaskService, FakeTaskRepository]:
    repo = FakeTaskRepository()
    id_gen = FakeIdGenerator()
    service = TaskService(task_repository=repo, id_generator=id_gen)
    return service, repo


def test_create_task_saves_task() -> None:
    service, repo = make_service()

    task = asyncio.run(
        service.create_task(
            user_id="user-1", title="Купить молоко", priority=1
        )
    )
    saved = asyncio.run(repo.find_by_id(task.id))
    assert task.title == "Купить молоко"
    assert task.user_id == "user-1"
    assert saved is task


def test_delete_missing_task_raises_error() -> None:
    service, _ = make_service()

    with pytest.raises(DomainError):
        asyncio.run(
            service.delete_task(
                task_id="no-such-id",
                user_id="user-1",
            )
        )
