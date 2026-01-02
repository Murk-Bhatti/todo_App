"""CLI entry point for the Todo application."""

import argparse
import sys

from src.services import TaskService


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser with all subcommands."""
    parser = argparse.ArgumentParser(
        prog="todo",
        description="In-Memory Todo CLI Application - Phase I"
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument(
        "--title", "-t",
        required=True,
        help="Task title (required)"
    )
    add_parser.add_argument(
        "--description", "-d",
        default="",
        help="Task description (optional)"
    )

    # List command
    subparsers.add_parser("list", help="List all tasks")

    # Update command
    update_parser = subparsers.add_parser("update", help="Update an existing task")
    update_parser.add_argument(
        "--id",
        type=int,
        required=True,
        help="Task ID to update"
    )
    update_parser.add_argument(
        "--title", "-t",
        help="New task title"
    )
    update_parser.add_argument(
        "--description", "-d",
        help="New task description"
    )

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument(
        "--id",
        type=int,
        required=True,
        help="Task ID to delete"
    )

    # Complete command
    complete_parser = subparsers.add_parser("complete", help="Toggle task completion status")
    complete_parser.add_argument(
        "--id",
        type=int,
        required=True,
        help="Task ID to toggle"
    )

    return parser


def main() -> None:
    """Main entry point for the CLI application."""
    parser = create_parser()
    args = parser.parse_args()

    # Create service instance
    service = TaskService()

    # Route to appropriate command handler
    if args.command == "add":
        # US1: Add a new task (T007, T009)
        result = service.add_task(args.title, args.description)
        if isinstance(result, str):
            # Error message
            print(result)
            sys.exit(1)
        else:
            # Success - print confirmation with task ID
            print(f"Task {result.id} created: {result.title}")
    elif args.command == "list":
        # US2: List all tasks (T011, T012, T013)
        tasks = service.get_all_tasks()
        if not tasks:
            print("No tasks found.")
        else:
            print("Tasks:")
            for task in tasks:
                status = "[x]" if task.completed else "[ ]"
                if task.description:
                    print(f"[{task.id}] {status} {task.title} - {task.description}")
                else:
                    print(f"[{task.id}] {status} {task.title}")
    elif args.command == "update":
        # US4: Update task details (T019, T022)
        if args.title is None and args.description is None:
            print("Error: At least one of --title or --description must be provided")
            sys.exit(1)
        result = service.update_task(args.id, args.title, args.description)
        if isinstance(result, str):
            # Error message
            print(result)
            sys.exit(1)
        else:
            # Success - print update confirmation
            print(f"Task {result.id} updated: {result.title}")
    elif args.command == "delete":
        # US5: Delete a task (T024, T026)
        result = service.delete_task(args.id)
        if isinstance(result, str):
            # Error message (task not found)
            print(result)
            sys.exit(1)
        else:
            # Success - print deletion confirmation
            print(f"Task {result.id} deleted: {result.title}")
    elif args.command == "complete":
        # US3: Toggle task completion status (T015, T017)
        result = service.toggle_complete(args.id)
        if isinstance(result, str):
            # Error message (task not found)
            print(result)
            sys.exit(1)
        else:
            # Success - print status change confirmation
            status = "completed" if result.completed else "incomplete"
            print(f"Task {result.id} marked as {status}: {result.title}")


if __name__ == "__main__":
    main()
