"""In-memory storage for tasks."""

from uuid import UUID

from app.models import Task


class TaskStorage:
    """Simple in-memory storage for tasks."""

    def __init__(self) -> None:
        self._tasks: dict[UUID, Task] = {}

    def create(self, task: Task) -> Task:
        """Create a new task."""
        self._tasks[task.id] = task
        return task

    def get(self, task_id: UUID) -> Task | None:
        """Get a task by ID."""
        return self._tasks.get(task_id)

    def list(self) -> list[Task]:
        """List all tasks."""
        return list(self._tasks.values())

    def update(self, task: Task) -> Task:
        """Update a task."""
        self._tasks[task.id] = task
        return task

    def delete(self, task_id: UUID) -> bool:
        """Delete a task."""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False


# Global storage instance
task_storage = TaskStorage()
