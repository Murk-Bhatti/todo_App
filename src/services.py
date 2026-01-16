"""Task service with business logic for the Todo CLI application."""

import json
import sys
from pathlib import Path

from src.models import Task

# T004: Data file path constant
DATA_FILE = Path(__file__).parent.parent / "todo_data.json"


class TaskService:
    """
    Service class for managing tasks.

    Provides CRUD operations for Task objects with JSON file persistence.
    Data is saved to todo_data.json after every mutation.
    """

    def __init__(self) -> None:
        """Initialize the task service and load existing data."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1
        self._load()  # T007: Load on startup

    def _load(self) -> None:
        """
        Load tasks from JSON file on startup.

        Handles:
        - Missing file (first run): Start with empty state
        - Corrupted JSON: Display error and exit
        - Invalid structure: Display error and exit
        """
        # T012: Handle missing file gracefully (US3)
        if not DATA_FILE.exists():
            return  # Start with empty state

        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)

            # T019: Validate JSON structure
            if not isinstance(data, dict) or "tasks" not in data:
                print("Error: Data file is corrupted. Please fix or delete todo_data.json")
                sys.exit(1)

            # T015: Load next_id from JSON (US4)
            self._next_id = data.get("next_id", 1)

            # Load tasks
            for task_data in data["tasks"]:
                task = Task.from_dict(task_data)
                self._tasks[task.id] = task

        except json.JSONDecodeError:
            # T017: Handle corrupted JSON
            print("Error: Data file is corrupted. Please fix or delete todo_data.json")
            sys.exit(1)
        except PermissionError:
            # T018: Handle permission errors
            print("Error: Cannot access todo_data.json - check file permissions")
            sys.exit(1)
        except KeyError as e:
            # T019: Handle invalid JSON structure
            print(f"Error: Data file is corrupted (missing key: {e}). Please fix or delete todo_data.json")
            sys.exit(1)

    def _save(self) -> None:
        """
        Save all tasks to JSON file.

        Called after every mutation (add, update, delete, complete).
        Creates file if it doesn't exist.
        """
        # T006, T014: Save tasks and next_id
        data = {
            "next_id": self._next_id,
            "tasks": [task.to_dict() for task in self._tasks.values()]
        }

        try:
            with open(DATA_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
        except PermissionError:
            print("Error: Cannot write to todo_data.json - check file permissions")
            sys.exit(1)
        except OSError as e:
            print(f"Error: Cannot save data - {e}")
            sys.exit(1)

    def add_task(self, title: str, description: str = "") -> Task | str:
        """
        Add a new task with the given title and description.

        Args:
            title: Required task title (must not be empty or whitespace-only)
            description: Optional task description

        Returns:
            Task object if successful, error string if validation fails
        """
        # Validate title (T008)
        if not title or not title.strip():
            return "Error: Title is required"

        # Create task with auto-increment ID (T006)
        task = Task(
            id=self._next_id,
            title=title.strip(),
            description=description,
            completed=False
        )

        # Store task and increment ID counter
        self._tasks[self._next_id] = task
        self._next_id += 1

        # T008: Save immediately after add
        self._save()

        return task

    def get_all_tasks(self) -> list[Task]:
        """
        Get all tasks in the storage.

        Returns:
            List of all Task objects (may be empty)
        """
        return list(self._tasks.values())

    def toggle_complete(self, task_id: int) -> Task | str:
        """
        Toggle the completion status of a task.

        Args:
            task_id: ID of the task to toggle

        Returns:
            Task object if successful, error string if task not found
        """
        # T016: Task-not-found error handling
        if task_id not in self._tasks:
            return f"Error: Task {task_id} not found"

        # T014: Toggle completed flag
        task = self._tasks[task_id]
        task.completed = not task.completed

        # T011: Save immediately after toggle
        self._save()

        return task

    def update_task(
        self, task_id: int, title: str | None = None, description: str | None = None
    ) -> Task | str:
        """
        Update a task's title and/or description.

        Args:
            task_id: ID of the task to update
            title: New title (optional, if None keeps existing)
            description: New description (optional, if None keeps existing)

        Returns:
            Task object if successful, error string if validation fails or task not found
        """
        # T021: Task-not-found error handling
        if task_id not in self._tasks:
            return f"Error: Task {task_id} not found"

        # T020: Empty title rejection
        if title is not None and (not title or not title.strip()):
            return "Error: Title cannot be empty"

        task = self._tasks[task_id]

        # T018: Update fields (preserves other fields)
        if title is not None:
            task.title = title.strip()
        if description is not None:
            task.description = description

        # T009: Save immediately after update
        self._save()

        return task

    def delete_task(self, task_id: int) -> Task | str:
        """
        Delete a task by ID.

        Args:
            task_id: ID of the task to delete

        Returns:
            Deleted Task object if successful, error string if task not found
        """
        # T025: Task-not-found error handling
        if task_id not in self._tasks:
            return f"Error: Task {task_id} not found"

        # T023: Remove task from storage
        task = self._tasks.pop(task_id)

        # T010: Save immediately after delete
        self._save()

        return task
