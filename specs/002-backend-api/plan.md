# Implementation Plan: Core Backend & Data Persistence

**Branch**: `002-backend-api` | **Date**: 2026-01-14 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/002-backend-api/spec.md`

## Summary

Implement a RESTful backend API using FastAPI and SQLModel for the Todo Full-Stack Web Application. The backend provides CRUD operations for tasks with JWT authentication, persistent storage in Neon PostgreSQL, and strict user isolation. All operations are stateless; user identity is derived solely from verified JWT tokens.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: FastAPI 0.100+, SQLModel 0.0.14+, pydantic-settings 2.0+, python-jose (JWT), httpx (testing)
**Storage**: Neon Serverless PostgreSQL with SQLModel ORM
**Testing**: pytest with httpx TestClient
**Target Platform**: Linux server (containerized deployment)
**Project Type**: Web application (backend only in this spec)
**Performance Goals**: <2s response time for all operations under normal load
**Constraints**: <100ms for auth validation; stateless; no session storage
**Scale/Scope**: MVP for hackathon; reasonable task counts per user (no pagination)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Spec-First, Agent-Driven Development | ✅ PASS | Spec created via `/sp.specify` before this plan |
| II. Agentic Dev Stack Workflow | ✅ PASS | Following Spec → Plan → Tasks → Implement |
| III. Separation of Concerns | ✅ PASS | Backend-only; no frontend logic |
| IV. Stateless Backend with User Isolation | ✅ PASS | JWT-based auth; user_id verified on every request |
| V. Deterministic Business Logic | ✅ PASS | Same inputs produce same outputs |
| VI. Production-Minded Security | ✅ PASS | JWT verification; env-based secrets |

**Technology Constraints Compliance**:
- ✅ Backend: FastAPI (Python)
- ✅ ORM: SQLModel
- ✅ Database: Neon Serverless PostgreSQL
- ✅ Authentication: JWT verification (tokens from Better Auth)

## Project Structure

### Documentation (this feature)

```text
specs/002-backend-api/
├── spec.md              # Feature specification
├── plan.md              # This file
├── research.md          # Phase 0: Research findings
├── data-model.md        # Phase 1: Entity definitions
├── quickstart.md        # Phase 1: Developer guide
├── contracts/
│   └── openapi.yaml     # Phase 1: API contract
├── checklists/
│   └── requirements.md  # Spec quality checklist
└── tasks.md             # Phase 2 output (/sp.tasks)
```

### Source Code (repository root)

```text
src/backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app entry, CORS, lifespan
│   ├── api/
│   │   ├── __init__.py
│   │   ├── deps.py          # get_current_user dependency
│   │   └── todos.py         # Task CRUD endpoints
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py        # Settings with pydantic-settings
│   │   ├── database.py      # SQLModel engine, get_session
│   │   └── security.py      # JWT decode/verify
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py          # Task SQLModel
│   └── schemas/
│       ├── __init__.py
│       ├── task.py          # TaskCreate, TaskUpdate, TaskResponse
│       └── error.py         # ErrorResponse schema
├── tests/
│   ├── __init__.py
│   ├── conftest.py          # Fixtures: test client, mock user
│   ├── test_tasks.py        # Task endpoint tests
│   └── test_auth.py         # Auth middleware tests
├── requirements.txt
└── .env.example
```

**Structure Decision**: Using `src/backend/` structure as per CLAUDE.md Application Structure section. This feature implements the backend portion only; frontend will be in separate `src/frontend/` directory.

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                      API Layer (FastAPI)                     │
├─────────────────────────────────────────────────────────────┤
│ GET /api/users/{user_id}/todos       → list_tasks()         │
│ POST /api/users/{user_id}/todos      → create_task()        │
│ GET /api/users/{user_id}/todos/{id}  → get_task()           │
│ PUT /api/users/{user_id}/todos/{id}  → update_task()        │
│ PATCH /api/users/{user_id}/todos/{id}→ toggle_task()        │
│ DELETE /api/users/{user_id}/todos/{id}→ delete_task()       │
├─────────────────────────────────────────────────────────────┤
│                   Dependency Layer                           │
├─────────────────────────────────────────────────────────────┤
│ get_current_user() ─► JWT Verify ─► User                    │
│ get_session()      ─► SQLModel Session                      │
├─────────────────────────────────────────────────────────────┤
│                   Data Layer (SQLModel)                      │
├─────────────────────────────────────────────────────────────┤
│ Task model ─► Neon PostgreSQL                               │
└─────────────────────────────────────────────────────────────┘
```

## Key Design Decisions

| Decision | Choice | Reference |
|----------|--------|-----------|
| Schema Design | Flat table with FK | [research.md](./research.md#decision-1) |
| JWT Strategy | Dependency injection | [research.md](./research.md#decision-2) |
| Environment Config | pydantic-settings | [research.md](./research.md#decision-3) |
| Error Handling | Standardized JSON | [research.md](./research.md#decision-4) |
| DB Connection | Connection pooling | [research.md](./research.md#decision-5) |
| URL Structure | User-scoped nested | [research.md](./research.md#decision-6) |

## API Contract Summary

Full contract in [contracts/openapi.yaml](./contracts/openapi.yaml).

| Operation | Method | Path | Auth | Response |
|-----------|--------|------|------|----------|
| List Tasks | GET | `/api/users/{user_id}/todos` | JWT | 200: TaskListResponse |
| Create Task | POST | `/api/users/{user_id}/todos` | JWT | 201: TaskResponse |
| Get Task | GET | `/api/users/{user_id}/todos/{task_id}` | JWT | 200: TaskResponse |
| Update Task | PUT | `/api/users/{user_id}/todos/{task_id}` | JWT | 200: TaskResponse |
| Toggle Status | PATCH | `/api/users/{user_id}/todos/{task_id}` | JWT | 200: TaskResponse |
| Delete Task | DELETE | `/api/users/{user_id}/todos/{task_id}` | JWT | 204: No Content |
| Health Check | GET | `/api/health` | None | 200: HealthResponse |

## Testing Strategy

### Test Categories

1. **Unit Tests**: Individual functions (JWT decode, validation)
2. **Integration Tests**: Full endpoint tests with test database
3. **Auth Tests**: JWT verification, user isolation

### Key Test Scenarios

| Scenario | Test | Expected |
|----------|------|----------|
| Valid CRUD | Create/Read/Update/Delete task | Success responses |
| User Isolation | Access other user's task | 403 Forbidden |
| Missing Auth | Request without JWT | 401 Unauthorized |
| Invalid JWT | Expired/malformed token | 401 Unauthorized |
| Not Found | Non-existent task_id | 404 Not Found |
| Validation | Missing title | 400 Bad Request |
| Persistence | Create, restart, read | Data survives |

### Test Fixtures

```python
# conftest.py (pseudocode)
@pytest.fixture
def test_user():
    return User(id=uuid4())

@pytest.fixture
def auth_headers(test_user):
    token = create_test_jwt(test_user.id)
    return {"Authorization": f"Bearer {token}"}

@pytest.fixture
def client():
    return TestClient(app)
```

## Complexity Tracking

> No violations detected. Design follows simplicity principle.

| Item | Status |
|------|--------|
| Single table schema | ✅ Simple |
| No repository pattern | ✅ Direct SQLModel |
| No service layer | ✅ Logic in routes |
| No caching | ✅ Not needed for MVP |

## Dependencies on Other Specs

| Spec | Dependency | Status |
|------|------------|--------|
| Authentication & API Security | JWT tokens issued by Better Auth | Token format assumed |
| Frontend Web Application | Consumes this API | No dependency |

## Risks and Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| Neon cold start latency | First request slow | Use connection pooling with `pool_pre_ping` |
| JWT secret mismatch | Auth failures | Document required env vars clearly |
| Schema migration issues | Data loss | Use Alembic for production migrations |

## Next Steps

1. Run `/sp.tasks` to generate actionable task breakdown
2. Implement tasks via `/sp.implement`
3. Validate against quickstart.md checklist
4. Integration test with frontend spec

---

**Plan Status**: ✅ Complete
**Ready for**: `/sp.tasks`
