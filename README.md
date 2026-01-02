# Todo CLI Application

A command-line todo application built with Python 3.13+ using only the standard library. Tasks persist across sessions via JSON file storage.

## Features

- **Add tasks** with title and optional description
- **List all tasks** with ID, status, and details
- **Update tasks** - modify title and/or description
- **Delete tasks** by ID
- **Toggle completion** - mark tasks complete/incomplete

## Requirements

- Python 3.13 or higher
- No external dependencies

## Usage

### Add a task

```bash
python -m src.main add --title "Buy groceries" --description "Milk, eggs, bread"
python -m src.main add -t "Call mom"
```

### List all tasks

```bash
python -m src.main list
```

### Update a task

```bash
python -m src.main update --id 1 --title "New title"
python -m src.main update --id 1 --description "Updated description"
python -m src.main update --id 1 --title "New title" --description "New description"
```

### Delete a task

```bash
python -m src.main delete --id 1
```

### Toggle task completion

```bash
python -m src.main complete --id 1
```

## Project Structure

```
src/
├── __init__.py     # Package marker
├── main.py         # CLI entry point
├── models.py       # Task data model
└── services.py     # Business logic with JSON persistence

todo_data.json      # Runtime data file (auto-created)
```

## Data Persistence

Tasks are automatically saved to `todo_data.json` in the project root after every change. The file is created on first use and loaded automatically on startup.

- Tasks survive program restarts
- Changes save immediately after each operation
- Task IDs remain stable (never reused after deletion)
- Graceful handling of missing or corrupted data files

## Development

This project follows the Spec-Driven Development (SDD) methodology. See the `specs/` directory for design documentation.

---

**Version**: 2.0.0 (Phase II - JSON Persistence)
**Author**: Claude Code
