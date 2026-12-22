class FakeTaskRepository:
    def __init__(self) -> None:
        self.tasks = {}

    async def add(self, task) -> None:
        self.tasks[task.id] = task

    async def find_by_id(self, task_id: int):
        return self.tasks.get(task_id)

    async def find_task_by_id(self, task_id):
        return await self.find_by_id(task_id)

    async def find_by_user_id(self, user_id: int):
        return [t for t in self.tasks.values() if t.user_id == user_id]

    async def delete(self, task_id: int):
        return self.tasks.pop(task_id, None)
