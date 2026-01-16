# Quickstart: Phase I – In-Memory Todo CLI

**Date**: 2025-12-31
**Spec**: [spec.md](./spec.md)

## Prerequisites

- Python 3.13 or higher
- No additional packages required (stdlib only)

## Installation

```bash
# Clone or navigate to the project directory
cd todo_App

# Verify Python version
python --version  # Should show Python 3.13+
```

## Usage

All commands are run from the project root directory:

```bash
python src/main.py <command> [options]
```

---

## Commands

### Add a Task

Create a new task with a title and optional description.

```bash
# Add task with title only
python src/main.py add --title "Buy groceries"

# Add task with title and description
python src/main.py add --title "Read book" --description "Chapter 5"

# Short form
python src/main.py add -t "Call mom" -d "Discuss weekend plans"
```

**Output**:
```text
Task 1 created: Buy groceries
```

---

### List All Tasks

Display all tasks with their status.

```bash
python src/main.py list
```

**Output (with tasks)**:
```text
Tasks:
[1] ☐ Buy groceries
[2] ☑ Call mom
[3] ☐ Read book - Chapter 5
```

**Output (empty)**:
```text
No tasks found.
```

---

### Update a Task

Modify a task's title or description (or both).

```bash
# Update title only
python src/main.py update --id 1 --title "Buy organic groceries"

# Update description only
python src/main.py update --id 1 --description "From the farmers market"

# Update both
python src/main.py update --id 1 --title "Shopping" --description "Weekly groceries"
```

**Output**:
```text
Task 1 updated successfully
```

**Error (task not found)**:
```text
Error: Task 99 not found
```

---

### Delete a Task

Remove a task from the list.

```bash
python src/main.py delete --id 1
```

**Output**:
```text
Task 1 deleted successfully
```

**Error (task not found)**:
```text
Error: Task 99 not found
```

---

### Mark Task Complete/Incomplete

Toggle a task's completion status.

```bash
python src/main.py complete --id 1
```

**Output (marking complete)**:
```text
Task 1 marked as complete
```

**Output (toggling to incomplete)**:
```text
Task 1 marked as incomplete
```

**Error (task not found)**:
```text
Error: Task 99 not found
```

---

## Example Session

```bash
# Start fresh - list shows empty
$ python src/main.py list
No tasks found.

# Add some tasks
$ python src/main.py add -t "Buy groceries" -d "Milk, eggs, bread"
Task 1 created: Buy groceries

$ python src/main.py add -t "Call mom"
Task 2 created: Call mom

$ python src/main.py add -t "Finish report"
Task 3 created: Finish report

# View all tasks
$ python src/main.py list
Tasks:
[1] ☐ Buy groceries - Milk, eggs, bread
[2] ☐ Call mom
[3] ☐ Finish report

# Mark one complete
$ python src/main.py complete --id 2
Task 2 marked as complete

# View again
$ python src/main.py list
Tasks:
[1] ☐ Buy groceries - Milk, eggs, bread
[2] ☑ Call mom
[3] ☐ Finish report

# Update a task
$ python src/main.py update --id 1 -t "Go shopping"
Task 1 updated successfully

# Delete a task
$ python src/main.py delete --id 3
Task 3 deleted successfully

# Final state
$ python src/main.py list
Tasks:
[1] ☐ Go shopping - Milk, eggs, bread
[2] ☑ Call mom
```

---

## Help

Get help for any command:

```bash
# General help
python src/main.py --help

# Command-specific help
python src/main.py add --help
python src/main.py update --help
```

---

## Important Notes

1. **In-Memory Only**: All tasks are lost when the program exits. This is by design for Phase I.

2. **Single Session**: Each command runs independently. To maintain state across commands, use a shell script or interactive mode (future phase).

3. **Task IDs**: IDs are assigned sequentially starting from 1. Deleted task IDs are not reused within a session.

---

**Quickstart Version**: 1.0.0
**Author**: Claude Code
