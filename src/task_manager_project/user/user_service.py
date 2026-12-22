from task_manager_project.shared.exceptions import (
    ConflictError,
    InvalidDataError,
    NotFoundError,
)
from task_manager_project.shared.hashing import Hasher
from task_manager_project.shared.id_generator import IdGenerator
from task_manager_project.shared.validation import (
    validate_name,
    validate_password,
)
from task_manager_project.user.user import User
from task_manager_project.user.user_repository import UserRepository


class UserService:
    def __init__(
        self,
        hasher: Hasher,
        user_repository: UserRepository,
        id_generator: IdGenerator,
    ):
        self._hasher = hasher
        self._user_repository = user_repository
        self._id_generator = id_generator

    async def register(self, name: str, password: str) -> User | None:
        validate_name(name)
        validate_password(password)
        register_user = await self._user_repository.find_by_name(name)
        if register_user is not None:
            raise ConflictError("User already exists")

        user = User(
            id=self._id_generator.generate(),
            name=name,
            hashed_password=self._hasher.hash(password),
        )
        await self._user_repository.add(user)
        return user

    async def login(self, name: str, password: str) -> User:
        validate_name(name)
        validate_password(password)
        user = await self._user_repository.find_by_name(name)

        if user is None:
            raise NotFoundError("Incorrect user credentials")

        if not self._hasher.verify(password, user.hashed_password):
            raise InvalidDataError("Incorrect user credentials")

        return user
