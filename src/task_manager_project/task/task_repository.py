from abc import abstractmethod
from typing import Protocol

from psycopg2.extensions import connection as PgConnection

from task_manager_project.task.task import Priority, Status, Task


class TaskRepository(Protocol):
    @abstractmethod
    def _row_to_task(
        self, row: tuple[str, str, str, Priority, Status]
    ) -> Task: ...

    @abstractmethod
    async def add(self, task: Task) -> None: ...

    @abstractmethod
    async def save(self, task: Task) -> None: ...

    @abstractmethod
    async def find_by_user_id(
        self, user_id: str, offset: int, take: int
    ) -> list[Task]: ...

    @abstractmethod
    async def find_task_by_id(self, task_id: str) -> Task | None: ...

    @abstractmethod
    async def delete_task(self, task_id: str) -> None: ...


class SQLTaskRepository(TaskRepository):
    def __init__(self, conn: PgConnection):
        self.conn: PgConnection = conn

    def _row_to_task(
        self, row: tuple[str, str, str, Priority, Status]
    ) -> Task:
        task_id, user_id, title, priority_val, status_val = row
        return Task(
            id=task_id,
            user_id=user_id,
            title=title,
            priority=Priority(priority_val),
            status=Status(status_val),
        )

    async def add(self, task: Task) -> None:
        with self.conn.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO tasks (id,
                 user_id,
                  title,
                   priority,
                    status)
                VALUES (%(id)s,
                 %(user_id)s,
                  %(title)s,
                   %(priority)s,
                    %(status)s)
                """,
                {
                    "id": task.id,
                    "user_id": task.user_id,
                    "title": task.title,
                    "priority": task.priority.value,
                    "status": task.status.value,
                },
            )
            self.conn.commit()

    async def save(self, task: Task) -> None:
        with self.conn.cursor() as cursor:
            cursor.execute(
                """UPDATE tasks
                SET user_id = %(user_id)s,
                  title = %(title)s,
                  priority = %(priority)s,
                  status =  %(status)s
                WHERE id = %(id)s;
                """,
                {
                    "id": task.id,
                    "user_id": task.user_id,
                    "title": task.title,
                    "priority": task.priority.value,
                    "status": task.status.value,
                },
            )
            self.conn.commit()

    async def find_by_user_id(
        self, user_id: str, offset: int, take: int
    ) -> list[Task]:
        with self.conn.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, user_id, title, priority, status
                FROM tasks
                WHERE user_id = %(user_id)s
                LIMIT %(take)s OFFSET %(offset)s;
                """,
                {
                    "user_id": user_id,
                    "take": take,
                    "offset": offset,
                },
            )
            row = cursor.fetchall()
            return [self._row_to_task(row) for row in row]

    async def find_task_by_id(self, task_id: str) -> Task | None:
        with self.conn.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, user_id, title, priority, status
                FROM tasks
                WHERE id = %(id)s;
                """,
                {"id": task_id},
            )
            rows = cursor.fetchone()
            if rows is None:
                return None
            return self._row_to_task(rows)

    async def delete_task(self, task_id: str) -> None:
        with self.conn.cursor() as cursor:
            cursor.execute(
                """
                DELETE FROM tasks
                WHERE id = %(id)s;
                """,
                {"id": task_id},
            )
        self.conn.commit()
