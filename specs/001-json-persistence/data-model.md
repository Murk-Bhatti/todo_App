# Data Model: JSON Persistence for Todo CLI

**Feature**: 001-json-persistence
**Date**: 2025-12-31
**Purpose**: Define data structures and JSON schema for persistence

---

## Entity: Task

The Task entity remains unchanged from Phase I. Serialization methods are added for JSON conversion.

### Attributes

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| id | integer | Yes | Auto-assigned | Unique identifier (positive, never reused) |
| title | string | Yes | - | Task title (non-empty, whitespace trimmed) |
| description | string | No | "" | Optional task description |
| completed | boolean | No | false | Completion status |

### Validation Rules

- `id`: Must be positive integer, assigned by system, immutable after creation
- `title`: Must be non-empty after whitespace trimming
- `description`: May be empty string, no length limit
- `completed`: Boolean only, defaults to false

### Serialization Methods

#### to_dict() -> dict

Converts Task instance to dictionary for JSON serialization.

**Returns**: Dictionary with keys matching JSON schema

```python
# Example output
{
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "completed": false
}
```

#### from_dict(data: dict) -> Task (classmethod)

Creates Task instance from dictionary (JSON deserialization).

**Parameters**: Dictionary with task fields
**Returns**: Task instance
**Raises**: KeyError if required fields missing

---

## Entity: TaskStore

The TaskStore represents the JSON file structure containing all tasks and metadata.

### Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "TaskStore",
  "description": "Storage format for Todo CLI tasks",
  "type": "object",
  "required": ["next_id", "tasks"],
  "properties": {
    "next_id": {
      "type": "integer",
      "minimum": 1,
      "description": "Next available task ID"
    },
    "tasks": {
      "type": "array",
      "items": {
        "$ref": "#/definitions/Task"
      },
      "description": "Array of all tasks"
    }
  },
  "definitions": {
    "Task": {
      "type": "object",
      "required": ["id", "title", "completed"],
      "properties": {
        "id": {
          "type": "integer",
          "minimum": 1
        },
        "title": {
          "type": "string",
          "minLength": 1
        },
        "description": {
          "type": "string",
          "default": ""
        },
        "completed": {
          "type": "boolean",
          "default": false
        }
      }
    }
  }
}
```

### Example File Content

```json
{
  "next_id": 4,
  "tasks": [
    {
      "id": 1,
      "title": "Buy groceries",
      "description": "Milk, eggs, bread",
      "completed": true
    },
    {
      "id": 2,
      "title": "Call dentist",
      "description": "",
      "completed": false
    },
    {
      "id": 3,
      "title": "Review code",
      "description": "PR #42",
      "completed": false
    }
  ]
}
```

### Empty State

When no tasks exist (first run or all deleted):

```json
{
  "next_id": 1,
  "tasks": []
}
```

---

## State Transitions

### Task Lifecycle

```
Created (add) → Active (incomplete) ⟷ Completed (complete toggle)
                     ↓
                 Deleted (delete)
```

### ID Counter Behavior

```
Initial: next_id = 1

After add: next_id = 2, task.id = 1
After add: next_id = 3, task.id = 2
After delete(1): next_id = 3 (unchanged)
After add: next_id = 4, task.id = 3

(IDs are never reused)
```

---

## File Location

- **Path**: `{project_root}/todo_data.json`
- **Encoding**: UTF-8
- **Format**: Pretty-printed JSON (indent=2)

---

## Compatibility Notes

- JSON format is forward-compatible (new fields can be added)
- Task IDs are stable across versions
- Empty `description` is serialized as `""` not omitted

---

**Data Model Version**: 1.0.0
**Author**: Claude Code
