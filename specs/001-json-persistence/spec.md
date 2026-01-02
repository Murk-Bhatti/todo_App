# Feature Specification: JSON Persistence for Todo CLI

**Feature Branch**: `001-json-persistence`
**Created**: 2025-12-31
**Status**: Draft
**Input**: User description: "Make In-Memory Todo CLI Stateful with JSON file persistence"

## Overview

Transform the Phase I in-memory Todo CLI into a stateful application where tasks persist across separate program runs. Tasks are stored in a JSON file and loaded automatically when the CLI starts, enabling users to manage their todo list across multiple sessions without losing data.

## Target Audience

- Hackathon judges evaluating persistent data solutions
- Students extending the Phase I Todo CLI to learn file I/O

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Persist Tasks Across Sessions (Priority: P1)

As a user, I want my tasks to be saved automatically so that when I close and reopen the application, all my tasks are still there with their original IDs and completion status.

**Why this priority**: This is the core value proposition - without persistence, the feature has no purpose.

**Independent Test**: Add a task, exit the program, restart, run `list` - the task should appear with the same ID and status.

**Acceptance Scenarios**:

1. **Given** I add a new task, **When** I exit and restart the program, **Then** my task appears in the list with its original ID
2. **Given** I have existing tasks, **When** I mark one complete and restart, **Then** the completion status is preserved
3. **Given** I delete a task and restart, **Then** the deleted task no longer appears
4. **Given** I update a task title and restart, **Then** the updated title is preserved

---

### User Story 2 - Automatic Save on Every Change (Priority: P1)

As a user, I want every change (add, update, delete, complete) to be saved immediately so that I never lose data even if the program crashes.

**Why this priority**: Immediate persistence ensures data integrity and user trust.

**Independent Test**: Add a task, kill the process abruptly, restart - the task should still exist.

**Acceptance Scenarios**:

1. **Given** I add a task, **When** the operation completes, **Then** the JSON file is updated immediately
2. **Given** I toggle task completion, **When** the operation completes, **Then** the JSON file reflects the new status
3. **Given** I update a task, **When** the operation completes, **Then** the JSON file contains the updated data
4. **Given** I delete a task, **When** the operation completes, **Then** the task is removed from the JSON file

---

### User Story 3 - Graceful First Run (Priority: P2)

As a new user, I want the application to work on first run even without an existing data file so that I can start using it immediately.

**Why this priority**: Essential for usability but secondary to core persistence.

**Independent Test**: Delete the JSON file, run `list` - should show "No tasks found" without errors.

**Acceptance Scenarios**:

1. **Given** no JSON file exists, **When** I run `list`, **Then** I see "No tasks found." with no errors
2. **Given** no JSON file exists, **When** I add a task, **Then** the file is created automatically with my task

---

### User Story 4 - Preserve Task IDs (Priority: P2)

As a user managing tasks over time, I want task IDs to remain stable so that I can reference tasks by their ID in scripts or notes.

**Why this priority**: ID stability is important for usability but the feature works without it.

**Independent Test**: Add tasks 1, 2, 3. Delete task 2. Add new task. The new task should be ID 4, not 2.

**Acceptance Scenarios**:

1. **Given** tasks with IDs 1, 2, 3 exist, **When** I delete task 2 and add a new task, **Then** the new task gets ID 4
2. **Given** I restart the program, **When** I add a new task, **Then** the ID counter continues from where it left off

---

### Edge Cases

- What happens when the JSON file is corrupted or invalid? System displays a clear error message and does not crash.
- What happens when the JSON file is deleted while the program is running? Next save operation recreates the file.
- What happens when disk is full? System displays a clear error message about save failure.
- What happens when JSON file has wrong permissions? System displays a clear error message.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST load tasks from `todo_data.json` in the project root on startup
- **FR-002**: System MUST save all tasks to `todo_data.json` after every successful operation (add, update, delete, complete)
- **FR-003**: System MUST create `todo_data.json` automatically if it does not exist
- **FR-004**: System MUST preserve the next available task ID across restarts
- **FR-005**: System MUST preserve all task attributes (id, title, description, completed) in JSON format
- **FR-006**: System MUST NOT change the existing CLI interface (commands, arguments, output format)
- **FR-007**: System MUST handle corrupted JSON files gracefully with a clear error message
- **FR-008**: System MUST handle file permission errors gracefully with a clear error message

### Non-Functional Requirements

- **NFR-001**: Python 3.13+ (same as Phase I)
- **NFR-002**: Standard library only - use `json` module for serialization
- **NFR-003**: Minimal code changes to existing Phase I structure
- **NFR-004**: File operations complete within 100ms for typical task lists (under 1000 tasks)

### Key Entities

- **Task**: Same as Phase I (id, title, description, completed)
- **TaskStore**: JSON file containing array of task objects plus metadata (next_id counter)

### Data Format

The JSON file structure:

```
{
  "next_id": [integer - next available task ID],
  "tasks": [
    {
      "id": [integer],
      "title": [string],
      "description": [string],
      "completed": [boolean]
    }
  ]
}
```

## Constraints

- **Storage**: JSON file only (no databases, no external storage)
- **Location**: `todo_data.json` in project root directory
- **Backward Compatibility**: Existing CLI commands unchanged
- **Scope**: No migration from Phase I (fresh start acceptable)

## Out of Scope

- Database integration
- Cloud storage or sync
- Multiple data files or profiles
- Data export/import commands
- Backup or versioning of data file
- Web UI or REST API
- Configuration file for storage location

## Assumptions

- Users have write permissions to the project root directory
- JSON file size will remain reasonable (under 1000 tasks typical)
- Single user, single process - no concurrent access concerns
- UTF-8 encoding for JSON file

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Tasks persist correctly across 10 consecutive program restarts
- **SC-002**: All 5 CLI commands (add, list, update, delete, complete) work identically to Phase I when data file exists
- **SC-003**: New installation works without manual file creation
- **SC-004**: Corrupted JSON file produces clear error message, not crash/traceback
- **SC-005**: Task IDs remain stable - deleting task N does not allow new tasks to reuse ID N

---

**Spec Version**: 1.0.0
**Author**: Claude Code
**Phase**: II (Persistence)
