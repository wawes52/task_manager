from abc import abstractmethod
from typing import Protocol
from task_manager_project.user.user import User


class UserRepository(Protocol):

    @abstractmethod
    def _row_to_user(self, row: tuple) -> User: ...

    @abstractmethod
    async def add(self, user: User) -> None: ...

    @abstractmethod
    async def find_by_name(self, name: str) -> User | None: ...

class SQLUserRepository(UserRepository):
    def __init__(self, conn):
        self.conn = conn

    def _row_to_user(self, row: tuple) -> User:
        id,name, hashed_password = row
        return User(
            id=id,
            name=name,
            hashed_password=hashed_password
        )

    async def add(self, user: User) -> None :
        with self.conn.cursor() as cursor:
            cursor.execute("""
            INSERT INTO users (id, name, hashed_password)
                VALUES (%(id)s, %(name)s, %(hashed_password)s)              
                """,
                {
                "id": user.id,
                "name": user.name,
                "hashed_password": user.hashed_password
            }
                           )
            self.conn.commit()

    async def find_by_name(self, name: str) -> User | None:
        with self.conn.cursor() as cursor:
            cursor.execute("""
            SELECT id,name,hashed_password
            FROM users
            WHERE name = %(name)s;
            """,{
                "name": name
            })
            row = cursor.fetchone()
        if row is None:
            return None
        return self._row_to_user(row)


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
