"""Task CRUD API endpoints."""

from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from ..core.database import get_session
from ..models.task import Task
from ..schemas.task import TaskCreate, TaskListResponse, TaskResponse, TaskUpdate
from .deps import CurrentUser

router = APIRouter(tags=["tasks"])


def verify_user_access(path_user_id: UUID, current_user_id: UUID) -> None:
    """
    Verify that the path user_id matches the authenticated user.

    Raises:
        HTTPException 403: If user_id mismatch (cross-user access attempt)
    """
    if path_user_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={
                "error": {
                    "code": "FORBIDDEN",
                    "message": "You do not have permission to access this resource",
                }
            },
        )


def get_task_or_404(
    session: Session, task_id: UUID, user_id: UUID
) -> Task:
    """
    Get a task by ID or raise 404 if not found.

    Also verifies task ownership (403 if not owned by user).

    Args:
        session: Database session
        task_id: Task UUID to find
        user_id: User UUID who should own the task

    Returns:
        The Task if found and owned by user

    Raises:
        HTTPException 404: If task not found
        HTTPException 403: If task not owned by user
    """
    task = session.get(Task, task_id)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": {
                    "code": "NOT_FOUND",
                    "message": "The requested task does not exist",
                    "details": {"task_id": str(task_id)},
                }
            },
        )

    if task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={
                "error": {
                    "code": "FORBIDDEN",
                    "message": "You do not have permission to access this task",
                }
            },
        )

    return task


# -----------------------------------------------------------------------------
# User Story 1: Create a New Task (P1)
# -----------------------------------------------------------------------------


@router.post(
    "/users/{user_id}/todos",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new task",
    description="Creates a new task owned by the specified user",
)
def create_task(
    user_id: UUID,
    task_data: TaskCreate,
    current_user: CurrentUser,
    session: Annotated[Session, Depends(get_session)],
) -> Task:
    """
    Create a new task for the authenticated user.

    - **user_id**: Must match the authenticated user's ID
    - **title**: Required, 1-200 characters
    - **description**: Optional, max 2000 characters
    """
    # Verify user_id matches authenticated user
    verify_user_access(user_id, current_user.id)

    # Create new task
    task = Task(
        user_id=current_user.id,
        title=task_data.title.strip(),
        description=task_data.description.strip() if task_data.description else None,
    )

    session.add(task)
    session.commit()
    session.refresh(task)

    return task


# -----------------------------------------------------------------------------
# User Story 2: View All My Tasks (P1)
# -----------------------------------------------------------------------------


@router.get(
    "/users/{user_id}/todos",
    response_model=TaskListResponse,
    summary="List all tasks for a user",
    description="Returns all tasks owned by the specified user, sorted by creation date (newest first)",
)
def list_tasks(
    user_id: UUID,
    current_user: CurrentUser,
    session: Annotated[Session, Depends(get_session)],
) -> TaskListResponse:
    """
    List all tasks for the authenticated user.

    Returns tasks sorted by creation date (newest first).
    """
    # Verify user_id matches authenticated user
    verify_user_access(user_id, current_user.id)

    # Query tasks for user, sorted by created_at DESC
    statement = (
        select(Task)
        .where(Task.user_id == current_user.id)
        .order_by(Task.created_at.desc())
    )
    tasks = session.exec(statement).all()

    return TaskListResponse(tasks=tasks, count=len(tasks))


# -----------------------------------------------------------------------------
# User Story 3: Update an Existing Task (P2)
# -----------------------------------------------------------------------------


@router.get(
    "/users/{user_id}/todos/{task_id}",
    response_model=TaskResponse,
    summary="Get a specific task",
    description="Returns a single task by ID if owned by the user",
)
def get_task(
    user_id: UUID,
    task_id: UUID,
    current_user: CurrentUser,
    session: Annotated[Session, Depends(get_session)],
) -> Task:
    """
    Get a single task by ID.

    Returns 404 if task doesn't exist, 403 if not owned by user.
    """
    # Verify user_id matches authenticated user
    verify_user_access(user_id, current_user.id)

    # Get task with ownership check
    task = get_task_or_404(session, task_id, current_user.id)

    return task


@router.put(
    "/users/{user_id}/todos/{task_id}",
    response_model=TaskResponse,
    summary="Update a task",
    description="Updates the title and/or description of a task",
)
def update_task(
    user_id: UUID,
    task_id: UUID,
    task_data: TaskUpdate,
    current_user: CurrentUser,
    session: Annotated[Session, Depends(get_session)],
) -> Task:
    """
    Update an existing task.

    Only updates fields that are provided (partial update).
    Returns 404 if task doesn't exist, 403 if not owned by user.
    """
    # Verify user_id matches authenticated user
    verify_user_access(user_id, current_user.id)

    # Get task with ownership check
    task = get_task_or_404(session, task_id, current_user.id)

    # Apply updates (only for provided fields)
    if task_data.title is not None:
        task.title = task_data.title.strip()
    if task_data.description is not None:
        task.description = task_data.description.strip() if task_data.description else None

    session.add(task)
    session.commit()
    session.refresh(task)

    return task


# -----------------------------------------------------------------------------
# User Story 4: Mark Task as Complete/Incomplete (P2)
# -----------------------------------------------------------------------------


@router.patch(
    "/users/{user_id}/todos/{task_id}",
    response_model=TaskResponse,
    summary="Toggle task completion status",
    description="Toggles the is_completed status of a task",
)
def toggle_task_status(
    user_id: UUID,
    task_id: UUID,
    current_user: CurrentUser,
    session: Annotated[Session, Depends(get_session)],
) -> Task:
    """
    Toggle the completion status of a task.

    If is_completed is True, sets to False. If False, sets to True.
    Returns 404 if task doesn't exist, 403 if not owned by user.
    """
    # Verify user_id matches authenticated user
    verify_user_access(user_id, current_user.id)

    # Get task with ownership check
    task = get_task_or_404(session, task_id, current_user.id)

    # Toggle completion status
    task.is_completed = not task.is_completed

    session.add(task)
    session.commit()
    session.refresh(task)

    return task


# -----------------------------------------------------------------------------
# User Story 5: Delete a Task (P3)
# -----------------------------------------------------------------------------


@router.delete(
    "/users/{user_id}/todos/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a task",
    description="Permanently removes a task",
)
def delete_task(
    user_id: UUID,
    task_id: UUID,
    current_user: CurrentUser,
    session: Annotated[Session, Depends(get_session)],
) -> None:
    """
    Delete a task permanently.

    Returns 204 No Content on success.
    Returns 404 if task doesn't exist, 403 if not owned by user.
    """
    # Verify user_id matches authenticated user
    verify_user_access(user_id, current_user.id)

    # Get task with ownership check
    task = get_task_or_404(session, task_id, current_user.id)

    # Delete task
    session.delete(task)
    session.commit()

    return None
