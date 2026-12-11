from task_manager_project.user.user import User


class AdminUser(User):
    def __init__(self, name):
        super().__init__(name)

    def remove_task_from_user(self, other_user, title):
        for part in other_user.tasks:
            if part.title == title:
                other_user.tasks.remove(part)
