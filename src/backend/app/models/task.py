"""Task database model using SQLModel."""

from datetime import datetime, timezone
from typing import Optional
from uuid import UUID, uuid4

from sqlmodel import Field, SQLModel


def _utc_now() -> datetime:
    """Return current UTC time as timezone-aware datetime."""
    return datetime.now(timezone.utc)


class Task(SQLModel, table=True):
    """
    Task model representing a todo item.

    Attributes:
        id: Unique identifier for the task (UUID)
        user_id: ID of the user who owns this task (FK reference)
        title: Task title (required, max 200 chars)
        description: Task description (optional, max 2000 chars)
        is_completed: Whether the task is completed (default: False)
        created_at: Timestamp when task was created
    """

    __tablename__ = "tasks"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(index=True, nullable=False)
    title: str = Field(max_length=200, nullable=False)
    description: Optional[str] = Field(default=None, max_length=2000)
    is_completed: bool = Field(default=False, nullable=False)
    created_at: datetime = Field(default_factory=_utc_now, nullable=False)
