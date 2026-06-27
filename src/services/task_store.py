from dataclasses import dataclass
from datetime import datetime


@dataclass
class Task:

    task_id: str
    interaction_id: str
    customer_id: str
    status: str
    created_at: datetime


class TaskStore:

    def __init__(self):
        self.tasks = {}

    def create(self, task: Task):
        self.tasks[task.task_id] = task

    def update(self, task_id, status):
        if task_id in self.tasks:
            self.tasks[task_id].status = status

    def get(self, task_id):
        return self.tasks.get(task_id)

    def pending(self):
        return [
            task
            for task in self.tasks.values()
            if task.status == "PENDING"
        ]