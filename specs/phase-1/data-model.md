# Data Model: Phase I – In-Memory Todo CLI

**Date**: 2025-12-31
**Spec**: [spec.md](./spec.md)
**Research**: [research.md](./research.md)

## Overview

This document defines the data model for Phase I of the Todo CLI application. The model consists of a single entity (Task) with no relationships, stored in memory.

---

## Entity: Task

### Definition

A Task represents a single todo item that a user wants to track.

### Attributes

| Attribute | Type | Required | Default | Constraints |
|-----------|------|----------|---------|-------------|
| `id` | `int` | Yes | Auto-generated | Unique, positive integer, auto-increment |
| `title` | `str` | Yes | — | Non-empty, whitespace-only rejected |
| `description` | `str` | No | `""` | May be empty string |
| `completed` | `bool` | No | `False` | Boolean toggle |

### Python Implementation

```python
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
```

### Validation Rules

| Rule | Trigger | Error Message |
|------|---------|---------------|
| VR-001 | `title` is empty or whitespace-only | "Error: Title is required" |
| VR-002 | `id` is not positive integer | "Error: Invalid task ID" |
| VR-003 | `id` does not exist in storage | "Error: Task {id} not found" |

### State Transitions

```text
                    add_task()
    [Not Exist] ─────────────────► [Incomplete]
                                        │
                                        │ toggle_complete()
                                        ▼
                                   [Complete]
                                        │
                                        │ toggle_complete()
                                        ▼
                                   [Incomplete]
                                        │
                                        │ delete_task()
                                        ▼
                                   [Not Exist]
```

---

## Storage Model

### In-Memory Structure

```python
class TaskService:
    _tasks: dict[int, Task]  # Primary storage
    _next_id: int            # ID counter
```

### Storage Invariants

1. **ID Uniqueness**: No two tasks share the same `id`
2. **ID Monotonicity**: `_next_id` always increases (never decreases or resets)
3. **Reference Integrity**: All IDs in `_tasks.keys()` are valid
4. **Ephemeral**: All data lost when program exits (by design)

### Access Patterns

| Operation | Method | Complexity |
|-----------|--------|------------|
| Create | `_tasks[id] = task` | O(1) |
| Read (by ID) | `_tasks.get(id)` | O(1) |
| Read (all) | `_tasks.values()` | O(n) |
| Update | `_tasks[id].field = value` | O(1) |
| Delete | `del _tasks[id]` | O(1) |

---

## Serialization

### Display Format (CLI Output)

**Single Task**:
```text
[1] Buy groceries
    Description: Milk, eggs, bread
    Status: ☐ Incomplete
```

**Task List**:
```text
Tasks:
[1] ☐ Buy groceries
[2] ☑ Call mom
[3] ☐ Finish report
```

**Empty List**:
```text
No tasks found.
```

### Symbols

| Status | Symbol | Meaning |
|--------|--------|---------|
| Incomplete | `☐` | `completed = False` |
| Complete | `☑` | `completed = True` |

---

## Mapping to Functional Requirements

| FR | Data Model Impact |
|----|-------------------|
| FR-001 | Create Task with title, description |
| FR-002 | Auto-assign `id` via `_next_id++` |
| FR-003 | Set `completed = False` on creation |
| FR-004 | Return created Task for confirmation |
| FR-005 | Iterate `_tasks.values()` for list |
| FR-006 | Display `id`, `title`, `completed` |
| FR-007 | Update `title` and/or `description` |
| FR-008 | Preserve `id` and `completed` on update |
| FR-009 | Delete by `id` from `_tasks` |
| FR-010 | Toggle `completed` boolean |
| FR-011 | Return error strings for invalid ops |
| FR-012 | Validate input before modifying state |

---

**Data Model Version**: 1.0.0
**Author**: Claude Code
