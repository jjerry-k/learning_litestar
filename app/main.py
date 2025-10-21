"""Main Litestar application with REST API endpoints."""

from datetime import datetime
from uuid import UUID

from litestar import Litestar, get, post, put, delete
from litestar.datastructures import State
from litestar.exceptions import NotFoundException
from litestar.status_codes import HTTP_201_CREATED, HTTP_204_NO_CONTENT

from app.models import CreateTaskDTO, Task, TaskStatus, UpdateTaskDTO
from app.storage import task_storage


@get("/")
async def health_check() -> dict[str, str]:
    """Health check endpoint."""
    return {"status": "healthy", "message": "Task Management API is running"}


@get("/tasks")
async def list_tasks() -> list[Task]:
    """Get all tasks."""
    return task_storage.list()


@get("/tasks/{task_id:uuid}")
async def get_task(task_id: UUID) -> Task:
    """Get a specific task by ID."""
    task = task_storage.get(task_id)
    if not task:
        raise NotFoundException(detail=f"Task with ID {task_id} not found")
    return task


@post("/tasks", status_code=HTTP_201_CREATED)
async def create_task(data: CreateTaskDTO) -> Task:
    """Create a new task."""
    task = Task(
        title=data.title,
        description=data.description,
        status=data.status,
    )
    return task_storage.create(task)


@put("/tasks/{task_id:uuid}")
async def update_task(task_id: UUID, data: UpdateTaskDTO) -> Task:
    """Update an existing task."""
    task = task_storage.get(task_id)
    if not task:
        raise NotFoundException(detail=f"Task with ID {task_id} not found")

    # Update only provided fields
    if data.title is not None:
        task.title = data.title
    if data.description is not None:
        task.description = data.description
    if data.status is not None:
        task.status = data.status

    task.updated_at = datetime.now()
    return task_storage.update(task)


@delete("/tasks/{task_id:uuid}", status_code=HTTP_204_NO_CONTENT)
async def delete_task(task_id: UUID) -> None:
    """Delete a task."""
    if not task_storage.delete(task_id):
        raise NotFoundException(detail=f"Task with ID {task_id} not found")


# Create the Litestar application
app = Litestar(
    route_handlers=[
        health_check,
        list_tasks,
        get_task,
        create_task,
        update_task,
        delete_task,
    ],
    debug=True,
)
