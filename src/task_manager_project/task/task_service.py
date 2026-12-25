from task_manager_project.shared.exceptions import (
    ConflictError,
    InvalidDataError,
    NotFoundError,
)
from task_manager_project.shared.id_generator import IdGenerator
from task_manager_project.shared.validation import (
    check_ownership_by_user_id,
<<<<<<< HEAD
    validate_priority,
    validate_title,
=======
    validate_title,validate_priority
>>>>>>> 6542546d8b528786a6ecc4476a0ef91855ffc9cc
)
from task_manager_project.task.task import Priority, Status, Task
from task_manager_project.task.task_repository import TaskRepository


class TaskService:
    def __init__(
        self,
        id_generator: IdGenerator,
        task_repository: TaskRepository,
    ):
        self._id_generator = id_generator
        self._task_repository = task_repository

    async def create_task(
        self, priority: str | int, title: str, user_id: str
    ) -> Task:

        validate_title(title)
        validate_priority(priority)
        priority = int(priority)
        try:
            valid_priority = Priority(priority)
        except ValueError as exc:
<<<<<<< HEAD
            raise InvalidDataError("Priority is invalid") from exc
=======
            raise InvalidDataError(
                "Priority is invalid"
            ) from exc
>>>>>>> 6542546d8b528786a6ecc4476a0ef91855ffc9cc

        task_id = self._id_generator.generate()
        task = Task(
            id=task_id,
            user_id=user_id,
            priority=valid_priority,
            title=title,
            status=Status.NEW,
        )
        await self._task_repository.add(task)
        return task

    async def get_user_tasks(
        self, user_id: str, offset: int, take: int
    ) -> list[Task]:
        return await self._task_repository.find_by_user_id(
            user_id=user_id, offset=offset, take=take
        )

    async def delete_task(self, user_id: str, task_id: str) -> None:
        task = await self._task_repository.find_task_by_id(task_id)
        if task is None:
            raise NotFoundError(
                "Task not found"
            )

        if not check_ownership_by_user_id(user_id, task):
            raise ConflictError(
                "You don't have permission to delete this task"
            )
        await self._task_repository.delete_task(task_id)

    async def update_priority(
        self, user_id: str, task_id: str, priority: str | int
    ) -> None:
        try:
            validate_priority(priority)
            priority = int(priority)
            valid_priority = Priority(priority)
        except ValueError:
            raise InvalidDataError(
                "Priority is invalid"
            )

        task = await self._task_repository.find_task_by_id(task_id)

        if task is None:
            raise NotFoundError(
                "Task not found"
            )

        if not check_ownership_by_user_id(user_id, task):
            raise ConflictError(
                "You don't have permission to change the priority"
            )

        task.change_priority(valid_priority)
        await self._task_repository.save(task)

    async def mark_as_done(
        self,
        task_id: str,
        user_id: str,
    ) -> None:
        task = await self._task_repository.find_task_by_id(task_id)

        if task is None:
            raise NotFoundError(
                "Task not found"
            )

        if not check_ownership_by_user_id(user_id, task):
            raise ConflictError(
                "You don't have permission to change the status"
            )

        task.mark_as_done()
        await self._task_repository.save(task)
