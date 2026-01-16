# Research: Phase I – In-Memory Todo CLI

**Date**: 2025-12-31
**Spec**: [spec.md](./spec.md)
**Plan**: [plan.md](./plan.md)

## Purpose

Document architectural decisions, alternatives considered, and rationale for Phase I implementation choices. All decisions align with Constitution v1.0.0 principles.

---

## Decision 1: Task ID Strategy

### Context

The spec requires unique task IDs (FR-002) for referencing tasks in update, delete, and complete operations.

### Options Considered

| Option | Pros | Cons |
|--------|------|------|
| **A: Auto-increment integer** | Simple, human-readable, easy to type | Resets on restart, not globally unique |
| **B: UUID** | Globally unique, collision-free | Complex, hard to type, overkill for single-user |
| **C: Timestamp-based** | Unique within session | Not human-friendly, parsing complexity |

### Decision

**Option A: Auto-increment integer IDs**

### Rationale

- Constitution Principle III (Simplicity First): Integers are the simplest viable solution
- Phase I is single-user, in-memory only — global uniqueness not required
- Human-readable IDs improve CLI usability
- Implementation: single counter variable in TaskService

### Implementation Notes

```python
class TaskService:
    def __init__(self):
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        task = Task(id=self._next_id, title=title, description=description)
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task
```

---

## Decision 2: Storage Mechanism

### Context

Tasks must be stored in memory during program execution (NFR-005). The storage must support efficient lookup by ID.

### Options Considered

| Option | Time Complexity | Pros | Cons |
|--------|-----------------|------|------|
| **A: Dict[int, Task]** | O(1) lookup | Fast ID access | Slightly more memory |
| **B: List[Task]** | O(n) lookup | Simple iteration | Slow for ID lookup |
| **C: OrderedDict** | O(1) lookup | Maintains order | Extra import, same as dict in Python 3.7+ |

### Decision

**Option A: Dictionary (Dict[int, Task])**

### Rationale

- O(1) lookup by ID is essential for update, delete, and complete operations
- Python dicts maintain insertion order since 3.7+, so list view is naturally ordered
- Standard library, no external dependencies
- Memory overhead negligible for in-memory CLI app

### Implementation Notes

```python
self._tasks: dict[int, Task] = {}

def get_task(self, task_id: int) -> Task | None:
    return self._tasks.get(task_id)

def delete_task(self, task_id: int) -> bool:
    if task_id in self._tasks:
        del self._tasks[task_id]
        return True
    return False
```

---

## Decision 3: CLI Framework

### Context

The application must provide a command-line interface for all five features (add, list, update, delete, complete). NFR-002 requires Python standard library only.

### Options Considered

| Option | Pros | Cons |
|--------|------|------|
| **A: argparse** | Standard library, full-featured | Verbose syntax |
| **B: click** | Clean API, decorators | External dependency |
| **C: typer** | Modern, type hints | External dependency |
| **D: sys.argv manual parsing** | No imports | Error-prone, reinventing wheel |

### Decision

**Option A: argparse (standard library)**

### Rationale

- Constitution Principle IV (No Unauthorized Implementation): Must use stdlib only
- argparse provides subcommands, type validation, help generation
- Well-documented, mature, battle-tested
- Meets all functional requirements

### Implementation Notes

```python
import argparse

def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Todo CLI Application")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("--title", "-t", required=True, help="Task title")
    add_parser.add_argument("--description", "-d", default="", help="Task description")

    # ... additional commands
    return parser
```

---

## Decision 4: Error Handling Approach

### Context

FR-011 requires appropriate error messages; FR-012 requires no crashes on invalid input.

### Options Considered

| Option | Pros | Cons |
|--------|------|------|
| **A: Return error strings** | Simple, direct CLI feedback | Less structured |
| **B: Custom exceptions** | Type-safe, catchable | Adds class hierarchy |
| **C: Result type (tuple)** | Explicit success/failure | More complex API |

### Decision

**Option A: Return error messages (strings)**

### Rationale

- Constitution Principle III (Simplicity First): Strings are sufficient for CLI error display
- No need for exception hierarchy in single-module service
- Easier to format for human-readable output (NFR-003)
- Can upgrade to exceptions in later phases if needed

### Implementation Notes

```python
def update_task(self, task_id: int, title: str | None = None,
                description: str | None = None) -> str:
    task = self._tasks.get(task_id)
    if not task:
        return f"Error: Task {task_id} not found"
    if title is not None:
        if not title.strip():
            return "Error: Title cannot be empty"
        task.title = title
    if description is not None:
        task.description = description
    return f"Task {task_id} updated successfully"
```

---

## Decision 5: Task Data Model

### Context

The spec defines a Task entity with id, title, description, and completed fields.

### Options Considered

| Option | Pros | Cons |
|--------|------|------|
| **A: @dataclass** | Clean syntax, auto __init__, __repr__ | Requires Python 3.7+ |
| **B: NamedTuple** | Immutable, lightweight | Immutable (bad for updates) |
| **C: Plain class** | Full control | Boilerplate code |
| **D: TypedDict** | Type hints for dicts | Not a true class |

### Decision

**Option A: dataclass**

### Rationale

- Python 3.13+ required (NFR-001), so dataclass available
- Reduces boilerplate while maintaining type safety
- Mutable by default (needed for update operations)
- Auto-generates __repr__ for debugging

### Implementation Notes

```python
from dataclasses import dataclass

@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    completed: bool = False
```

---

## Summary

| Decision | Choice | Aligned Principle |
|----------|--------|-------------------|
| Task ID | Auto-increment integer | III. Simplicity First |
| Storage | Dict[int, Task] | III. Simplicity First |
| CLI | argparse | IV. No Unauthorized Implementation |
| Errors | Return strings | III. Simplicity First |
| Model | @dataclass | III. Simplicity First |

All decisions satisfy Constitution v1.0.0 requirements and are documented for traceability per Principle II (Agentic Dev Stack).

---

**Research Version**: 1.0.0
**Author**: Claude Code
