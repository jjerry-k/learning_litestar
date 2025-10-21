"""Data models for the task management API."""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from uuid import UUID, uuid4


class TaskStatus(str, Enum):
    """Task status enumeration."""

    TODO = "todo"
    IN_PROGRESS = "in_progress"
    DONE = "done"


@dataclass
class Task:
    """Task model."""

    title: str
    description: str | None = None
    status: TaskStatus = TaskStatus.TODO
    id: UUID = field(default_factory=uuid4)
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)


@dataclass
class CreateTaskDTO:
    """Data transfer object for creating a task."""

    title: str
    description: str | None = None
    status: TaskStatus = TaskStatus.TODO


@dataclass
class UpdateTaskDTO:
    """Data transfer object for updating a task."""

    title: str | None = None
    description: str | None = None
    status: TaskStatus | None = None
