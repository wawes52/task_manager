from enum import Enum

from task_manager_project.shared.exceptions import ConflictError


class Status(Enum):
    NEW = "new"
    DONE = "done"


class Priority(Enum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3


class Task:
    def __init__(
        self,
        id: str,
        user_id: str,
        title: str,
        priority: Priority,
        status: Status,
    ):
        self.user_id: str = user_id
        self.id: str = id
        self.title: str = title
        self.priority: Priority = priority
        self.status: Status = status

    def __str__(self) -> str:
        return (
            f"Task {self.title}: Priority: {self.priority},"
            f" Status: {self.status}, ID: {self.id}"
        )

    def mark_as_done(self) -> Status:
        if self.status == Status.DONE:
            raise ConflictError("Task is already done")
        self.status = Status.DONE
        return self.status

    def change_priority(self, priority: Priority) -> Priority:
        if self.priority is priority:
            raise ConflictError("This priority is already set")
        self.priority = priority
        return self.priority
