# Feature Specification: Core Backend & Data Persistence

**Feature Branch**: `002-backend-api`
**Created**: 2026-01-14
**Status**: Draft
**Input**: User description: "Core Backend & Data Persistence – Todo Full-Stack Web Application"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Create a New Task (Priority: P1)

As an authenticated user, I want to create a new todo task so that I can track items I need to complete.

**Why this priority**: Creating tasks is the foundational capability. Without the ability to add tasks, no other functionality provides value. This is the minimum viable product entry point.

**Independent Test**: Can be fully tested by sending a valid create request with authentication and verifying the task is persisted and returned with a unique identifier.

**Acceptance Scenarios**:

1. **Given** a user is authenticated with a valid JWT token, **When** they submit a request to create a task with a title "Buy groceries" and description "Milk, eggs, bread", **Then** the system creates the task with a unique ID, sets status to incomplete, assigns ownership to the authenticated user, and returns the complete task data.

2. **Given** a user is authenticated, **When** they submit a create request with only a title (no description), **Then** the system creates the task successfully with an empty description.

3. **Given** a user is authenticated, **When** they submit a create request without a title, **Then** the system rejects the request with a validation error indicating title is required.

4. **Given** a request is made without authentication, **When** the create endpoint is called, **Then** the system returns an unauthorized error (401).

---

### User Story 2 - View All My Tasks (Priority: P1)

As an authenticated user, I want to view all my tasks so that I can see what I need to work on.

**Why this priority**: Viewing tasks is equally critical as creating them. Users must be able to retrieve their task list to interact with the system meaningfully.

**Independent Test**: Can be fully tested by creating tasks for a user, then retrieving the list and verifying all created tasks are returned, sorted appropriately, and no tasks from other users appear.

**Acceptance Scenarios**:

1. **Given** a user has 5 tasks in the system, **When** they request their task list, **Then** the system returns all 5 tasks belonging to that user only.

2. **Given** a user has no tasks, **When** they request their task list, **Then** the system returns an empty list (not an error).

3. **Given** two users exist with tasks, **When** User A requests their task list, **Then** only User A's tasks are returned (never User B's tasks).

4. **Given** an unauthenticated request, **When** the list endpoint is called, **Then** the system returns an unauthorized error (401).

---

### User Story 3 - Update an Existing Task (Priority: P2)

As an authenticated user, I want to update my task's title or description so that I can correct mistakes or add details.

**Why this priority**: Updates are important but secondary to create/view. Users need to refine tasks, but the core workflow works without this initially.

**Independent Test**: Can be fully tested by creating a task, sending an update request with new title/description, and verifying the changes are persisted.

**Acceptance Scenarios**:

1. **Given** a user owns a task with ID 123, **When** they submit an update with a new title "Buy organic groceries", **Then** the task title is updated and the change persists across requests.

2. **Given** a user owns a task, **When** they update only the description, **Then** only the description changes and the title remains unchanged.

3. **Given** a user attempts to update a task they do not own, **When** the update request is submitted, **Then** the system returns a forbidden error (403).

4. **Given** a user attempts to update a non-existent task, **When** the update request is submitted, **Then** the system returns a not found error (404).

---

### User Story 4 - Mark Task as Complete/Incomplete (Priority: P2)

As an authenticated user, I want to toggle my task's completion status so that I can track my progress.

**Why this priority**: Completion tracking is a core todo feature, but slightly lower than CRUD basics since the system is functional without it.

**Independent Test**: Can be fully tested by creating a task, toggling its status, and verifying the status change persists.

**Acceptance Scenarios**:

1. **Given** a user owns an incomplete task, **When** they mark it as complete, **Then** the task status changes to complete and the change persists.

2. **Given** a user owns a complete task, **When** they mark it as incomplete, **Then** the task status changes back to incomplete.

3. **Given** a user attempts to toggle a task they do not own, **When** the toggle request is submitted, **Then** the system returns a forbidden error (403).

---

### User Story 5 - Delete a Task (Priority: P3)

As an authenticated user, I want to delete a task so that I can remove items I no longer need.

**Why this priority**: Deletion is useful but not critical for MVP. Users can ignore completed tasks initially.

**Independent Test**: Can be fully tested by creating a task, deleting it, and verifying it no longer appears in the task list.

**Acceptance Scenarios**:

1. **Given** a user owns a task with ID 456, **When** they delete it, **Then** the task is permanently removed and no longer appears in their task list.

2. **Given** a user attempts to delete a task they do not own, **When** the delete request is submitted, **Then** the system returns a forbidden error (403).

3. **Given** a user attempts to delete a non-existent task, **When** the delete request is submitted, **Then** the system returns a not found error (404).

---

### Edge Cases

- What happens when a user's JWT token expires mid-session? The system returns 401 and the user must re-authenticate.
- What happens when the database is temporarily unavailable? The system returns a 503 service unavailable error with a user-friendly message.
- What happens when a task title exceeds maximum length? The system returns a 400 validation error with specific field information.
- What happens when two requests try to update the same task simultaneously? The last write wins; no locking is implemented (acceptable for single-user task lists).
- What happens when a user ID in the URL doesn't match the authenticated user? The system returns 403 forbidden, preventing cross-user access.

## Requirements *(mandatory)*

### Functional Requirements

**Task Management**
- **FR-001**: System MUST allow authenticated users to create tasks with a title (required) and description (optional).
- **FR-002**: System MUST assign a unique identifier to each task upon creation.
- **FR-003**: System MUST set new tasks to incomplete status by default.
- **FR-004**: System MUST allow authenticated users to retrieve all their own tasks.
- **FR-005**: System MUST allow authenticated users to update the title and/or description of their own tasks.
- **FR-006**: System MUST allow authenticated users to toggle the completion status of their own tasks.
- **FR-007**: System MUST allow authenticated users to delete their own tasks.
- **FR-008**: System MUST return tasks sorted by creation date (newest first) by default.

**Data Persistence**
- **FR-009**: System MUST persist all task data to the database immediately upon creation/update/deletion.
- **FR-010**: System MUST maintain data integrity across service restarts.
- **FR-011**: System MUST automatically record creation timestamp for each task.

**User Isolation**
- **FR-012**: System MUST associate every task with exactly one user (the creator).
- **FR-013**: System MUST prevent users from accessing tasks belonging to other users.
- **FR-014**: System MUST verify that the user ID in the request path matches the authenticated user's ID.

**Authentication**
- **FR-015**: System MUST require a valid JWT token for all task operations.
- **FR-016**: System MUST verify JWT signature using the shared secret.
- **FR-017**: System MUST extract user identity from verified JWT claims only.
- **FR-018**: System MUST reject requests with missing, invalid, or expired tokens with 401 status.

**Error Handling**
- **FR-019**: System MUST return appropriate HTTP status codes for all error conditions (400, 401, 403, 404, 500, 503).
- **FR-020**: System MUST return error responses with clear, actionable messages.
- **FR-021**: System MUST validate all input data and reject malformed requests with 400 status.

### Key Entities

- **Task**: Represents a todo item. Contains unique identifier, title (required, max 200 characters), description (optional, max 2000 characters), completion status (boolean), owner reference, and creation timestamp.

- **User**: Represents the task owner. Contains unique identifier and is referenced by tasks. User management itself is handled by the Auth spec; this spec only references users for task ownership.

## Assumptions

- JWT tokens are issued by Better Auth and contain a `sub` (subject) claim with the user ID.
- The database schema will be created/migrated as part of implementation; no existing schema to preserve.
- Task titles are limited to 200 characters; descriptions to 2000 characters (reasonable defaults for a todo app).
- Tasks are returned newest-first by default; no pagination required for MVP (assumes reasonable task counts per user).
- Soft delete is not required; tasks are permanently removed on deletion.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: All 5 task operations (create, read, update, toggle status, delete) complete successfully for authenticated users.
- **SC-002**: Task data survives service restarts with 100% data integrity.
- **SC-003**: Users can only access their own tasks; cross-user access attempts are blocked 100% of the time.
- **SC-004**: Invalid or missing authentication returns 401 status within 100ms.
- **SC-005**: All valid task operations complete and return results within 2 seconds under normal load.
- **SC-006**: Error responses include clear messages that help users understand what went wrong.
- **SC-007**: The system correctly handles all edge cases defined in this specification.

## Out of Scope

- Frontend interface (separate spec: Frontend Web Application)
- User registration and login (separate spec: Authentication & API Security)
- Advanced task features: tags, priorities, due dates, reminders, recurring tasks
- Task sharing or collaboration between users
- Pagination, filtering, or search capabilities
- Real-time updates or notifications
- Performance optimization beyond basic correctness
- Rate limiting or throttling
- Audit logging or analytics
