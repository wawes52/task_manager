from abc import abstractmethod
from typing import Protocol
from task_manager_project.task.task import Task, Priority, Status


class TaskRepository(Protocol):

    @abstractmethod
    def _row_to_task(self,row) -> Task: ...

    @abstractmethod
    def insure_table(self) -> None: ...

    @abstractmethod
    async def add(self, task: Task) -> None: ...

    @abstractmethod
    async def save(self, task: Task) -> None: ...

    @abstractmethod
    async def find_by_user_id(self, user_id: str, offset: int, take: int) -> list[Task]: ...

    @abstractmethod
    async def find_task_by_id(self, task_id: str) -> Task | None: ...

    @abstractmethod
    async def delete_task(self, task_id: str) -> None: ...


class SQLTaskRepository(TaskRepository):

    def __init__(self, conn):
        self.conn = conn

    def _row_to_task(self, row: tuple) -> Task:
        task_id, user_id, title, priority_val, status_val = row
        return Task(
            id=task_id,
            user_id=user_id,
            title=title,
            priority=Priority(priority_val),
            status=Status(status_val),
        )

    def insure_table(self) -> None:
        with self.conn.cursor() as cursor:
            cursor.execute(
                """CREATE TABLE IF NOT EXISTS tasks (
                    id TEXT PRIMARY KEY, 
                    user_id TEXT,
                    title TEXT NOT NULL,
                    priority INTEGER NOT NULL CHECK (priority IN(1,2,3)),
                    status TEXT NOT NULL
                ); 
            """)

    async def add(self, task: Task) -> None:
        with self.conn.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO tasks (id, user_id, title, priority, status)
                VALUES (%s, %s, %s, %s, %s)
                """,
                (
                    task.id,
                    task.user_id,
                    task.title,
                    task.priority.value,
                    task.status.value
                )
            )
            self.conn.commit()

    async def save(self, task: Task) -> None:
        with self.conn.cursor() as cursor:
            cursor.execute(
                """UPDATE tasks
                SET user_id = %s
                    title = %s
                    priority = %s
                    status = %s
                WHERE id = %s;
                """,
                (
                    task.id,
                    task.user_id,
                    task.title,
                    task.priority.value,
                    task.status.value
                )
            )
            self.conn.commit()

    async def find_by_user_id(self, user_id: str, offset: int, take: int) -> list[Task]:
        with self.conn.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, user_id, title, priority, status
                FROM tasks
                WHERE id = %s
                LIMIT %s OFFSET %s;
                """,
                (user_id,take,offset)
            )
            row = cursor.fetchall()
            return row

    async def find_task_by_id(self, task_id: str) -> Task | None:
        with self.conn.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, user_id, title, priority, status
                FROM tasks
                WHERE id = %s;
                """,
                (task_id,)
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
                WHERE id = %s,
                """,
                (task_id,),
            )
        self.conn.commit()
