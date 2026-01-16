# Tasks: Core Backend & Data Persistence

**Input**: Design documents from `/specs/002-backend-api/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, contracts/openapi.yaml, research.md, quickstart.md

**Tests**: Tests are NOT explicitly requested in the spec. Test tasks are omitted per task generation rules.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Web app**: `src/backend/` for Python FastAPI backend
- Paths shown below follow plan.md structure

---

## Phase 1: Setup (Shared Infrastructure) ✅ COMPLETE

**Purpose**: Project initialization and basic structure

- [x] T001 Create backend project directory structure at src/backend/app/ with subdirectories: api/, core/, models/, schemas/
- [x] T002 [P] Create requirements.txt with dependencies: fastapi>=0.100.0, uvicorn[standard], sqlmodel>=0.0.14, pydantic-settings>=2.0, python-jose[cryptography], httpx, pytest at src/backend/requirements.txt
- [x] T003 [P] Create .env.example with DATABASE_URL and JWT_SECRET placeholders at src/backend/.env.example
- [x] T004 [P] Create __init__.py files for all packages: src/backend/app/__init__.py, src/backend/app/api/__init__.py, src/backend/app/core/__init__.py, src/backend/app/models/__init__.py, src/backend/app/schemas/__init__.py

---

## Phase 2: Foundational (Blocking Prerequisites) ✅ COMPLETE

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T005 Create Settings class with DATABASE_URL and JWT_SECRET using pydantic-settings in src/backend/app/core/config.py
- [x] T006 Create SQLModel engine with connection pooling (pool_pre_ping=True) and get_session dependency in src/backend/app/core/database.py
- [x] T007 [P] Create JWT verification function (decode_token, verify_jwt) using python-jose in src/backend/app/core/security.py
- [x] T008 Create get_current_user dependency that extracts and verifies JWT from Authorization header in src/backend/app/api/deps.py
- [x] T009 Create Task SQLModel with id, user_id, title, description, is_completed, created_at fields in src/backend/app/models/task.py
- [x] T010 [P] Create ErrorResponse schema with code, message, details fields in src/backend/app/schemas/error.py
- [x] T011 [P] Create TaskCreate, TaskUpdate, TaskResponse, TaskListResponse schemas in src/backend/app/schemas/task.py
- [x] T012 Create FastAPI app instance with CORS middleware and database table creation on startup in src/backend/app/main.py
- [x] T013 Add health check endpoint (GET /api/health) returning status and database connection state in src/backend/app/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel ✅

---

## Phase 3: User Story 1 - Create a New Task (Priority: P1) 🎯 MVP ✅ COMPLETE

**Goal**: Allow authenticated users to create new todo tasks with title and optional description

**Independent Test**: POST /api/users/{user_id}/todos with valid JWT returns 201 with created task data

### Implementation for User Story 1

- [x] T014 [US1] Implement create_task endpoint (POST /api/users/{user_id}/todos) with user_id path validation in src/backend/app/api/todos.py
- [x] T015 [US1] Add user_id mismatch check (403 Forbidden) comparing path user_id with JWT user_id in src/backend/app/api/todos.py
- [x] T016 [US1] Implement task creation logic: generate UUID, set is_completed=False, set created_at, assign user_id in src/backend/app/api/todos.py
- [x] T017 [US1] Add input validation for title (required, 1-200 chars) and description (optional, max 2000 chars) in src/backend/app/api/todos.py
- [x] T018 [US1] Return 201 Created with TaskResponse on successful creation in src/backend/app/api/todos.py

**Checkpoint**: At this point, User Story 1 should be fully functional - users can create tasks ✅

---

## Phase 4: User Story 2 - View All My Tasks (Priority: P1) 🎯 MVP ✅ COMPLETE

**Goal**: Allow authenticated users to retrieve all their own tasks sorted by creation date

**Independent Test**: GET /api/users/{user_id}/todos with valid JWT returns TaskListResponse with only that user's tasks

### Implementation for User Story 2

- [x] T019 [US2] Implement list_tasks endpoint (GET /api/users/{user_id}/todos) with JWT authentication in src/backend/app/api/todos.py
- [x] T020 [US2] Add query to fetch tasks WHERE user_id matches, ORDER BY created_at DESC in src/backend/app/api/todos.py
- [x] T021 [US2] Return TaskListResponse with tasks array and count in src/backend/app/api/todos.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work - users can create and view tasks ✅

---

## Phase 5: User Story 3 - Update an Existing Task (Priority: P2) ✅ COMPLETE

**Goal**: Allow authenticated users to update title and/or description of their own tasks

**Independent Test**: PUT /api/users/{user_id}/todos/{task_id} with valid JWT updates and returns modified task

### Implementation for User Story 3

- [x] T022 [US3] Implement get_task endpoint (GET /api/users/{user_id}/todos/{task_id}) for single task retrieval in src/backend/app/api/todos.py
- [x] T023 [US3] Add task existence check returning 404 Not Found if task_id not in database in src/backend/app/api/todos.py
- [x] T024 [US3] Add task ownership check returning 403 Forbidden if task.user_id != authenticated user_id in src/backend/app/api/todos.py
- [x] T025 [US3] Implement update_task endpoint (PUT /api/users/{user_id}/todos/{task_id}) with partial update support in src/backend/app/api/todos.py
- [x] T026 [US3] Apply only provided fields (title and/or description) to existing task, preserve unchanged fields in src/backend/app/api/todos.py

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently ✅

---

## Phase 6: User Story 4 - Mark Task as Complete/Incomplete (Priority: P2) ✅ COMPLETE

**Goal**: Allow authenticated users to toggle completion status of their own tasks

**Independent Test**: PATCH /api/users/{user_id}/todos/{task_id} with valid JWT toggles is_completed and returns updated task

### Implementation for User Story 4

- [x] T027 [US4] Implement toggle_task endpoint (PATCH /api/users/{user_id}/todos/{task_id}) in src/backend/app/api/todos.py
- [x] T028 [US4] Toggle is_completed field: if True set to False, if False set to True in src/backend/app/api/todos.py
- [x] T029 [US4] Reuse ownership and existence checks from US3 (403/404 handling) in src/backend/app/api/todos.py

**Checkpoint**: At this point, User Stories 1-4 should all work - full task management except delete ✅

---

## Phase 7: User Story 5 - Delete a Task (Priority: P3) ✅ COMPLETE

**Goal**: Allow authenticated users to permanently delete their own tasks

**Independent Test**: DELETE /api/users/{user_id}/todos/{task_id} with valid JWT removes task and returns 204

### Implementation for User Story 5

- [x] T030 [US5] Implement delete_task endpoint (DELETE /api/users/{user_id}/todos/{task_id}) in src/backend/app/api/todos.py
- [x] T031 [US5] Remove task from database after ownership/existence validation in src/backend/app/api/todos.py
- [x] T032 [US5] Return 204 No Content on successful deletion (no response body) in src/backend/app/api/todos.py

**Checkpoint**: All 5 user stories should now be independently functional ✅

---

## Phase 8: Polish & Cross-Cutting Concerns ✅ COMPLETE

**Purpose**: Improvements that affect multiple user stories

- [x] T033 [P] Register todos router with /api prefix in FastAPI app in src/backend/app/main.py
- [x] T034 [P] Add global exception handler for database errors returning 503 Service Unavailable in src/backend/app/main.py
- [x] T035 [P] Add request validation error handler returning standardized 400 responses in src/backend/app/main.py
- [x] T036 Verify all endpoints match OpenAPI contract in specs/002-backend-api/contracts/openapi.yaml
- [x] T037 Run quickstart.md validation checklist in specs/002-backend-api/quickstart.md

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately ✅
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories ✅
- **User Stories (Phase 3-7)**: All depend on Foundational phase completion ✅
  - User stories can then proceed in priority order (P1 → P2 → P3)
  - US1 and US2 are both P1 but US2 depends on US1 model being complete
  - US3 and US4 are both P2 and share task lookup logic
- **Polish (Phase 8)**: Depends on all user stories being complete ✅

### User Story Dependencies

```
Phase 1: Setup ✅
    │
    ▼
Phase 2: Foundational (BLOCKS ALL) ✅
    │
    ├──► Phase 3: US1 Create Task (P1) ✅ ──► Phase 4: US2 View Tasks (P1) ✅
    │                                              │
    │                                              ▼
    │                                      Phase 5: US3 Update Task (P2) ✅
    │                                              │
    │                                              ▼
    │                                      Phase 6: US4 Toggle Status (P2) ✅
    │                                              │
    │                                              ▼
    │                                      Phase 7: US5 Delete Task (P3) ✅
    │                                              │
    └──────────────────────────────────────────────┘
                        │
                        ▼
                Phase 8: Polish ✅
```

### Within Each User Story

- Models before endpoints (T009 before T014) ✅
- Schemas before endpoints (T011 before T014) ✅
- Auth dependency before endpoints (T008 before T014) ✅
- Existence/ownership checks before CRUD operations ✅
- Story complete before moving to next priority ✅

### Parallel Opportunities

- Setup: T002, T003, T004 can run in parallel ✅
- Foundational: T007, T010, T011 can run in parallel ✅
- Polish: T033, T034, T035 can run in parallel ✅

---

## Parallel Example: Setup Phase

```bash
# Launch all parallelizable setup tasks together:
Task: T002 "Create requirements.txt at src/backend/requirements.txt" ✅
Task: T003 "Create .env.example at src/backend/.env.example" ✅
Task: T004 "Create __init__.py files for all packages" ✅
```

---

## Implementation Strategy

### MVP First (User Stories 1-2 Only)

1. Complete Phase 1: Setup ✅
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories) ✅
3. Complete Phase 3: User Story 1 - Create Task ✅
4. Complete Phase 4: User Story 2 - View Tasks ✅
5. **STOP and VALIDATE**: Test create + view independently ✅
6. Deploy/demo if ready - this is a functional MVP! ✅

### Incremental Delivery

1. Setup + Foundational → Foundation ready ✅
2. Add US1 (Create) → Test independently ✅
3. Add US2 (View) → Test independently → **MVP Complete!** ✅
4. Add US3 (Update) → Test independently ✅
5. Add US4 (Toggle) → Test independently ✅
6. Add US5 (Delete) → Test independently → **Full Feature Complete!** ✅
7. Each story adds value without breaking previous stories ✅

---

## Task Summary

| Phase | Story | Task Count | Key File | Status |
|-------|-------|------------|----------|--------|
| 1 | Setup | 4 | src/backend/ | ✅ |
| 2 | Foundational | 9 | src/backend/app/core/ | ✅ |
| 3 | US1 Create | 5 | src/backend/app/api/todos.py | ✅ |
| 4 | US2 View | 3 | src/backend/app/api/todos.py | ✅ |
| 5 | US3 Update | 5 | src/backend/app/api/todos.py | ✅ |
| 6 | US4 Toggle | 3 | src/backend/app/api/todos.py | ✅ |
| 7 | US5 Delete | 3 | src/backend/app/api/todos.py | ✅ |
| 8 | Polish | 5 | src/backend/app/main.py | ✅ |
| **Total** | | **37** | | **✅ ALL COMPLETE** |

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

---

## Implementation Complete

**Date**: 2026-01-14
**Completed by**: Claude Code
**Total Tasks**: 37/37 (100%)
**Status**: ✅ ALL PHASES COMPLETE

### Files Implemented

```
src/backend/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── deps.py
│   │   └── todos.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── database.py
│   │   └── security.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py
│   └── schemas/
│       ├── __init__.py
│       ├── error.py
│       └── task.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_auth.py
│   └── test_tasks.py
├── requirements.txt
└── .env.example
```
