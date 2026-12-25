from task_manager_project.shared.exceptions import InvalidDataError
from task_manager_project.task.task import Task


def validate_name(name: str) -> bool:
    min_length_name = 5
    max_length = 20
    if len(name) > max_length or len(name) < min_length_name:
        raise InvalidDataError(
            f"Minimum symbol:{min_length_name},Maximum sybmol:{max_length}"
        )
    return True


def validate_password(password: str) -> bool:
    min_length_password = 8
    max_length = 20
    if len(password) > max_length or len(password) < min_length_password:
        raise InvalidDataError(
            f"Minimum symbol:{min_length_password},Maximum sybmol:{max_length}"
        )
    return True


def validate_title(title: str) -> bool:
    min_length_task = 5
    max_length = 25
    if len(title) > max_length or len(title) < min_length_task:
        raise InvalidDataError(
            f"Minimum symbol:{min_length_task},Maximum sybmol:{max_length}"
        )
    return True

def validate_priority(priority) -> bool:
    priority = str(priority)
    if priority not in ["1","2","3"]:
        raise InvalidDataError(
            f"Incorrect priority"
        )
    return True

def validate_priority(priority) -> bool:
    priority = str(priority)
    if priority not in ["1", "2", "3"]:
        raise InvalidDataError("Incorrect priority")
    return True


def check_ownership_by_user_id(user_id: str, task: Task) -> bool:
    return task.user_id == user_id
