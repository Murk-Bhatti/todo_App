"""Task request and response schemas."""

from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, Field


class TaskCreate(BaseModel):
    """Schema for creating a new task."""

    title: str = Field(
        min_length=1,
        max_length=200,
        description="Task title (required)",
        examples=["Buy groceries"],
    )
    description: Optional[str] = Field(
        default=None,
        max_length=2000,
        description="Task description (optional)",
        examples=["Milk, eggs, bread"],
    )


class TaskUpdate(BaseModel):
    """Schema for updating an existing task."""

    title: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=200,
        description="New task title (optional)",
        examples=["Buy organic groceries"],
    )
    description: Optional[str] = Field(
        default=None,
        max_length=2000,
        description="New task description (optional)",
        examples=["Organic milk, free-range eggs"],
    )


class TaskResponse(BaseModel):
    """Schema for task response."""

    id: UUID = Field(description="Unique task identifier")
    user_id: UUID = Field(description="Owner's user ID")
    title: str = Field(description="Task title")
    description: Optional[str] = Field(description="Task description")
    is_completed: bool = Field(description="Whether the task is completed")
    created_at: datetime = Field(description="When the task was created")

    model_config = {"from_attributes": True}


class TaskListResponse(BaseModel):
    """Schema for list of tasks response."""

    tasks: list[TaskResponse] = Field(description="List of tasks")
    count: int = Field(description="Total number of tasks")
