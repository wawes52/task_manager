import asyncio
import os

import psycopg2
from dotenv import load_dotenv

from task_manager_project.data.init_db import init_db
from task_manager_project.shared.exceptions import DomainError
from task_manager_project.shared.hashing import Pbkdf2Hasher
from task_manager_project.shared.id_generator import UUIDIdGenerator
from task_manager_project.task.task_repository import SQLTaskRepository
from task_manager_project.task.task_service import TaskService
from task_manager_project.user.user import User
from task_manager_project.user.user_repository import SQLUserRepository
from task_manager_project.user.user_service import UserService

# TODO: tests
# TODO: FastApi

load_dotenv()

if __name__ == "__main__":
    conn = psycopg2.connect(
        host=os.environ["DATABASE_HOST"],
        port=int(os.environ.get("DB_PORT", "5432")),
        user=os.environ["DATABASE_USER"],
        password=os.environ["DATABASE_PASSWORD"],
        database=os.environ["DATABASE_NAME"],
    )
    init_db(conn)
    _task_repository = SQLTaskRepository(conn=conn)
    _user_repository = SQLUserRepository(conn=conn)
    _id_generator = UUIDIdGenerator()
    _task_service = TaskService(
        task_repository=_task_repository,
        id_generator=_id_generator,
    )
    _hasher = Pbkdf2Hasher()
    _user_service = UserService(
        hasher=_hasher,
        user_repository=_user_repository,
        id_generator=_id_generator,
    )

    while True:
        print("1 - Login")
        print("2 - Registration")
        use_case = input("Select category: (1-2)").strip()
        current_user: User | None = None
        try:
            match use_case:
                case "1":
                    name = input("Enter name")
                    plain_password = input("Enter password")
                    current_user = asyncio.run(
                        _user_service.login(name=name, password=plain_password)
                    )
                    print(f"Welcome {name}")

                case "2":
                    name = input("Enter name")
                    plain_password = input("Enter password")

                    current_user = asyncio.run(
                        _user_service.register(
                            name=name, password=plain_password
                        )
                    )
                    print(f"Welcome {name}")

        except DomainError as e:
            print(f" Input error: {e}")
            print("Try again.\n")
            continue

        while True:
            if current_user is None:
                break
            print("1 - Create task")
            print("2 - Delete task")
            print("3 - Change priority")
            print("4 - Mark as done")
            print("5 - Get the list of tasks")
            print("6 - Log out")
            choice = input("Select category: (1-6)").strip()

            try:
                match choice:
                    case "1":
                        title = input("Enter task name").strip()

                        priority = int(input("Enter priority task: '1-3'"))
                        asyncio.run(
                            _task_service.create_task(
                                priority=priority,
                                title=title,
                                user_id=current_user.id,
                            )
                        )
                        print("Task created")

                    case "2":
                        task_id = str(input("Enter task id").strip())
                        asyncio.run(
                            _task_service.delete_task(
                                task_id=task_id, user_id=current_user.id
                            )
                        )
                        print("Task deleted")

                    case "3":
                        task_id = str(input("Input task id").strip())
                        priority = int(input("Input priority").strip())
                        asyncio.run(
                            _task_service.update_priority(
                                task_id=task_id,
                                priority=priority,
                                user_id=current_user.id,
                            )
                        )
                        print("Task's priority changed")

                    case "4":
                        task_id = str(input("Input task id").strip())
                        asyncio.run(
                            _task_service.mark_as_done(
                                task_id=task_id, user_id=current_user.id
                            )
                        )
                        print("Task done")

                    case "5":
                        offset = int(
                            input("Enter the number of tasks you want to skip")
                        )
                        take = int(
                            input("Enter the number of tasks you want to show")
                        )
                        tasks = asyncio.run(
                            _task_service.get_user_tasks(
                                user_id=current_user.id,
                                take=take,
                                offset=offset,
                            )
                        )
                        for task in tasks:
                            print(task)

                    case "6":
                        break
            except DomainError as e:
                print(f" Enter error: {e}")
                print("Try again.\n")
                continue
