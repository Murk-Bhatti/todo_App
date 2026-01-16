# Data Model: Frontend Web Application

**Feature Branch**: `003-frontend-web-app`
**Date**: 2026-01-16
**Status**: Complete

## Overview

This document defines the frontend data model for the Frontend Web Application feature. All types mirror the backend API contracts to ensure type safety across the stack.

---

## Entity: Task (Display Model)

The primary entity displayed in the UI. Matches the backend TaskResponse schema.

### TypeScript Interface

```typescript
interface Task {
  id: string;           // UUID
  user_id: string;      // UUID - owner reference
  title: string;        // 1-200 characters
  description: string | null;  // 0-2000 characters or null
  is_completed: boolean;
  created_at: string;   // ISO 8601 datetime
}
```

### UI State Mapping

| Field | Display | Behavior |
|-------|---------|----------|
| `id` | Hidden | Used as React key, API calls |
| `user_id` | Hidden | Validated against session |
| `title` | Primary text | Editable, required |
| `description` | Secondary text | Editable, collapsible if long |
| `is_completed` | Checkbox/strikethrough | Toggle on click |
| `created_at` | Relative time | "2 hours ago", sorted desc |

---

## Entity: TaskCreate (Input)

Used when creating a new task via the form.

### TypeScript Interface

```typescript
interface TaskCreate {
  title: string;        // Required, 1-200 chars
  description?: string; // Optional, max 2000 chars
}
```

### Zod Validation Schema

```typescript
const taskCreateSchema = z.object({
  title: z
    .string()
    .min(1, "Title is required")
    .max(200, "Title must be 200 characters or less"),
  description: z
    .string()
    .max(2000, "Description must be 2000 characters or less")
    .optional()
    .transform(val => val || undefined), // Empty string → undefined
});
```

---

## Entity: TaskUpdate (Input)

Used when editing an existing task. All fields optional (partial update).

### TypeScript Interface

```typescript
interface TaskUpdate {
  title?: string;       // Optional, 1-200 chars if provided
  description?: string; // Optional, max 2000 chars if provided
}
```

### Zod Validation Schema

```typescript
const taskUpdateSchema = z.object({
  title: z
    .string()
    .min(1, "Title cannot be empty")
    .max(200, "Title must be 200 characters or less")
    .optional(),
  description: z
    .string()
    .max(2000, "Description must be 2000 characters or less")
    .optional(),
});
```

---

## Entity: TaskListResponse (API Response)

Returned when fetching the user's task list.

### TypeScript Interface

```typescript
interface TaskListResponse {
  tasks: Task[];
  count: number;
}
```

---

## Entity: User Session

Represents the authenticated user's session state in the frontend.

### TypeScript Interface

```typescript
interface UserSession {
  id: string;           // UUID from JWT sub claim
  email: string;        // User's email
  name?: string;        // Display name (optional)
  isAuthenticated: boolean;
}
```

### Auth State (from Better Auth)

```typescript
interface AuthState {
  user: UserSession | null;
  token: string | null;   // JWT for API calls
  loading: boolean;       // Auth state loading
  error: Error | null;    // Auth error
}
```

---

## Entity: API Error Response

Standardized error format from backend API.

### TypeScript Interface

```typescript
interface ApiError {
  error: {
    code: string;       // e.g., "VALIDATION_ERROR", "UNAUTHORIZED"
    message: string;    // Human-readable message
    details?: Record<string, unknown>; // Additional context
  };
}

// Error codes
type ErrorCode =
  | "VALIDATION_ERROR"  // 400
  | "UNAUTHORIZED"      // 401
  | "FORBIDDEN"         // 403
  | "NOT_FOUND"         // 404
  | "INTERNAL_ERROR";   // 500
```

---

## Entity: UI State

Represents the state of async operations in the UI.

### TypeScript Interface

```typescript
type LoadingState = "idle" | "loading" | "success" | "error";

interface AsyncState<T> {
  data: T | null;
  status: LoadingState;
  error: Error | null;
}

// Example usage
interface TaskListState extends AsyncState<Task[]> {
  // Additional task-specific state
  editingTaskId: string | null;
  deletingTaskId: string | null;
}
```

---

## Entity: Toast Notification

Used for displaying feedback messages.

### TypeScript Interface

```typescript
interface Toast {
  id: string;
  type: "success" | "error" | "info" | "warning";
  message: string;
  duration?: number;    // Auto-dismiss in ms (default: 5000)
}
```

---

## State Transitions

### Task UI States

```
┌─────────┐  create   ┌───────────┐  save   ┌──────────┐
│ viewing │ ────────► │  editing  │ ──────► │ viewing  │
└─────────┘           └───────────┘         └──────────┘
     │                      │
     │ delete               │ cancel
     ▼                      ▼
┌─────────┐           ┌───────────┐
│ confirm │           │  viewing  │
└─────────┘           └───────────┘
     │
     │ yes/no
     ▼
┌─────────┐
│ removed │ (or cancel back to viewing)
└─────────┘
```

### Auth States

```
┌───────────────┐  login success  ┌───────────────┐
│ unauthenticated│ ─────────────► │ authenticated │
└───────────────┘                 └───────────────┘
        ▲                                │
        │ logout / token expire          │
        └────────────────────────────────┘
```

---

## Component Props Types

### TaskCard

```typescript
interface TaskCardProps {
  task: Task;
  onToggle: (taskId: string) => Promise<void>;
  onEdit: (taskId: string) => void;
  onDelete: (taskId: string) => Promise<void>;
  isLoading?: boolean;
}
```

### TaskForm

```typescript
interface TaskFormProps {
  initialData?: TaskUpdate;
  onSubmit: (data: TaskCreate | TaskUpdate) => Promise<void>;
  onCancel?: () => void;
  isEditing?: boolean;
  isLoading?: boolean;
}
```

### TaskList

```typescript
interface TaskListProps {
  tasks: Task[];
  onToggle: (taskId: string) => Promise<void>;
  onEdit: (taskId: string) => void;
  onDelete: (taskId: string) => Promise<void>;
  isLoading?: boolean;
  error?: Error | null;
  onRetry?: () => void;
}
```

---

## API Endpoint Mapping

| UI Action | Endpoint | Method | Request | Response |
|-----------|----------|--------|---------|----------|
| Load tasks | `/users/{id}/todos` | GET | - | TaskListResponse |
| Create task | `/users/{id}/todos` | POST | TaskCreate | Task |
| Update task | `/users/{id}/todos/{taskId}` | PUT | TaskUpdate | Task |
| Toggle task | `/users/{id}/todos/{taskId}` | PATCH | - | Task |
| Delete task | `/users/{id}/todos/{taskId}` | DELETE | - | 204 |

---

## Notes

1. **Camel vs Snake Case**: Backend uses `snake_case` (Python), frontend uses `camelCase` (TypeScript). API client handles conversion.
2. **Date Handling**: `created_at` is ISO 8601 string; use date-fns or similar for formatting.
3. **Optimistic Updates**: UI updates immediately, reverts on API failure.
4. **Type Safety**: All API responses are validated against TypeScript interfaces.
