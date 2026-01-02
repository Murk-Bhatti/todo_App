"""Task data model for the Todo CLI application."""

from dataclasses import dataclass


@dataclass
class Task:
    """
    Represents a todo task in the system.

    Attributes:
        id: Unique identifier (auto-increment integer)
        title: Required task title (non-empty)
        description: Optional task description
        completed: Task completion status (default False)
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False

    def to_dict(self) -> dict:
        """
        Convert Task to dictionary for JSON serialization.

        Returns:
            Dictionary with task attributes
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        """
        Create Task instance from dictionary (JSON deserialization).

        Args:
            data: Dictionary with task fields

        Returns:
            Task instance

        Raises:
            KeyError: If required fields are missing
        """
        return cls(
            id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            completed=data.get("completed", False)
        )
