# Data Model: Core Backend & Data Persistence

**Feature Branch**: `002-backend-api`
**Date**: 2026-01-14
**Status**: Complete

## Overview

This document defines the data model for the Core Backend & Data Persistence feature. The model is intentionally simple per Constitution Principle V (Deterministic Business Logic) and Governance (Simplicity supersedes cleverness).

---

## Entity: Task

The primary entity for this feature. Represents a single todo item owned by a user.

### Attributes

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| `id` | UUID | PK, auto-generated | Unique identifier for the task |
| `user_id` | UUID | FK → users.id, NOT NULL, indexed | Owner of the task |
| `title` | String | NOT NULL, max 200 chars | Task title (required) |
| `description` | String | NULL allowed, max 2000 chars | Task description (optional) |
| `is_completed` | Boolean | NOT NULL, default FALSE | Completion status |
| `created_at` | Timestamp | NOT NULL, auto-generated | When the task was created |

### Indexes

| Index Name | Columns | Purpose |
|------------|---------|---------|
| `pk_tasks` | `id` | Primary key lookup |
| `ix_tasks_user_created` | `(user_id, created_at DESC)` | List user's tasks sorted by newest first |

### Relationships

```
User (1) ──────< Task (many)
     │              │
     │ id ◄─────── user_id
```

- One User can have many Tasks
- Each Task belongs to exactly one User
- Deleting a User should cascade delete their Tasks (handled by DB constraint)

---

## Entity: User (Reference Only)

The User entity is managed by the Authentication & API Security spec. This spec only references users for task ownership.

### Referenced Attributes

| Field | Type | Description |
|-------|------|-------------|
| `id` | UUID | Unique identifier (from JWT `sub` claim) |

**Note**: User management (create, update, delete) is OUT OF SCOPE for this spec.

---

## State Transitions

### Task Completion Status

```
┌─────────────┐    toggle()    ┌─────────────┐
│ is_completed │ ◄───────────► │ is_completed │
│   = false   │               │   = true    │
└─────────────┘               └─────────────┘
     (default)
```

- New tasks start with `is_completed = false`
- Toggle operation flips the current value
- No other status values exist (simple boolean)

### Task Lifecycle

```
[Created] ──► [Active] ──► [Completed] ──► [Deleted]
    │             │              │             │
    │             │              │             │
    └─────────────┴──────────────┘             │
                  │                            │
                  └───── toggle ───────────────┘

                  Any state can transition to Deleted
```

---

## Validation Rules

### Title

- **Required**: Cannot be null or empty
- **Max Length**: 200 characters
- **Trimming**: Leading/trailing whitespace should be trimmed
- **Min Length**: At least 1 character after trimming

### Description

- **Optional**: Can be null or empty string
- **Max Length**: 2000 characters
- **Trimming**: Leading/trailing whitespace should be trimmed

### User ID

- **Required**: Cannot be null
- **Format**: Must be a valid UUID
- **Existence**: Must reference an existing user (enforced by FK constraint)

---

## SQLModel Definition (Reference)

```python
from sqlmodel import SQLModel, Field
from uuid import UUID, uuid4
from datetime import datetime

class Task(SQLModel, table=True):
    __tablename__ = "tasks"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key="users.id", index=True, nullable=False)
    title: str = Field(max_length=200, nullable=False)
    description: str | None = Field(default=None, max_length=2000)
    is_completed: bool = Field(default=False, nullable=False)
    created_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
```

---

## Database Schema (SQL Reference)

```sql
CREATE TABLE tasks (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title VARCHAR(200) NOT NULL,
    description VARCHAR(2000),
    is_completed BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE INDEX ix_tasks_user_created ON tasks(user_id, created_at DESC);
```

---

## Request/Response Schemas

### TaskCreate (Input)

```json
{
  "title": "string (required, 1-200 chars)",
  "description": "string (optional, 0-2000 chars)"
}
```

### TaskUpdate (Input)

```json
{
  "title": "string (optional, 1-200 chars if provided)",
  "description": "string (optional, 0-2000 chars if provided)"
}
```

### TaskResponse (Output)

```json
{
  "id": "uuid",
  "user_id": "uuid",
  "title": "string",
  "description": "string | null",
  "is_completed": "boolean",
  "created_at": "ISO 8601 datetime"
}
```

### TaskListResponse (Output)

```json
{
  "tasks": [
    { /* TaskResponse */ },
    { /* TaskResponse */ }
  ],
  "count": "integer"
}
```

---

## Notes

1. **No Soft Delete**: Tasks are permanently deleted per spec assumptions.
2. **No Updated_at**: Out of scope; can be added in future phase if needed.
3. **No Pagination**: Out of scope for MVP; assumes reasonable task counts.
4. **UUID v4**: Used for all identifiers for global uniqueness.
