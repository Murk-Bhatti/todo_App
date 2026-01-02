# Quickstart: Todo CLI with JSON Persistence

**Feature**: 001-json-persistence
**Date**: 2025-12-31

---

## Overview

The Todo CLI now persists your tasks to a JSON file. All your tasks survive across program runs - no more losing your todo list when you close the terminal!

## Getting Started

### First Run

Just start using the CLI. No setup required!

```bash
# Add your first task
python -m src.main add --title "Learn Python"

# Your task is automatically saved to todo_data.json
```

### Basic Usage

All commands work exactly as before:

```bash
# Add a task
python -m src.main add --title "Buy groceries" --description "Milk, eggs, bread"

# List all tasks (persisted across runs!)
python -m src.main list

# Mark a task complete
python -m src.main complete --id 1

# Update a task
python -m src.main update --id 1 --title "Buy organic groceries"

# Delete a task
python -m src.main delete --id 1
```

## What's New

### Automatic Persistence

- Tasks are saved immediately after every change
- Close your terminal - your tasks are safe
- Reopen anytime - pick up where you left off

### Data File

Your tasks are stored in `todo_data.json` in the project root:

```json
{
  "next_id": 3,
  "tasks": [
    {
      "id": 1,
      "title": "Buy groceries",
      "description": "Milk, eggs, bread",
      "completed": false
    },
    {
      "id": 2,
      "title": "Call mom",
      "description": "",
      "completed": true
    }
  ]
}
```

### Stable Task IDs

Task IDs never change and are never reused:
- Add task 1, 2, 3
- Delete task 2
- Add new task → gets ID 4 (not 2)

## Error Handling

### Corrupted Data File

If the JSON file becomes corrupted:

```
Error: Data file is corrupted. Please fix or delete todo_data.json
```

**Solution**: Either fix the JSON syntax or delete `todo_data.json` to start fresh.

### Permission Issues

```
Error: Cannot access todo_data.json - check file permissions
```

**Solution**: Ensure you have read/write permissions to the project directory.

## Examples

### Workflow: Multi-Session Usage

```bash
# Session 1: Create tasks
$ python -m src.main add --title "Review PR #42"
Task 1 created: Review PR #42

$ python -m src.main add --title "Write tests"
Task 2 created: Write tests

# Close terminal, come back later...

# Session 2: Check your tasks
$ python -m src.main list
Tasks:
[1] ☐ Review PR #42
[2] ☐ Write tests

$ python -m src.main complete --id 1
Task 1 marked as completed: Review PR #42

# Session 3: Continue working
$ python -m src.main list
Tasks:
[1] ☑ Review PR #42
[2] ☐ Write tests
```

### Starting Fresh

To reset your todo list:

```bash
# Option 1: Delete all tasks one by one
python -m src.main delete --id 1

# Option 2: Delete the data file
rm todo_data.json  # Linux/macOS
del todo_data.json # Windows
```

## Limitations

- Single user only (no concurrent access support)
- Data stored locally (no cloud sync)
- No backup/versioning of data file

---

**Quickstart Version**: 1.0.0
**Author**: Claude Code
