# Research: Core Backend & Data Persistence

**Feature Branch**: `002-backend-api`
**Date**: 2026-01-14
**Status**: Complete

## Overview

This document captures research findings and architectural decisions for the Core Backend & Data Persistence feature. All decisions align with the Phase II Constitution v2.0.0.

---

## Decision 1: Database Schema Design

**Question**: Flat table vs normalized schema for tasks?

### Decision: Flat Table with Foreign Key Reference

Use a single `tasks` table with a foreign key to the `users` table. No additional normalization required.

### Rationale

1. **Simplicity**: A todo app has a simple domain model (User owns Tasks). Over-normalization adds complexity without benefit.
2. **Performance**: Single-table queries are faster; no joins needed for basic CRUD operations.
3. **Constitution Alignment**: Principle V (Deterministic Business Logic) and Governance (Simplicity supersedes cleverness) favor the simpler approach.
4. **SQLModel Compatibility**: SQLModel works naturally with flat models and simple relationships.

### Alternatives Considered

| Alternative | Rejected Because |
|-------------|------------------|
| Fully normalized (separate status table) | Over-engineering for boolean status field |
| Document store (JSONB) | Loses type safety; harder to query/filter |
| Multi-table categories | Out of scope (no tags/priorities in Phase II) |

### Schema Decision

```
users (referenced, not created by this spec)
├── id: UUID (PK)
├── email: String
└── ... (managed by Auth spec)

tasks
├── id: UUID (PK)
├── user_id: UUID (FK → users.id)
├── title: String (max 200, required)
├── description: String (max 2000, optional)
├── is_completed: Boolean (default: false)
├── created_at: Timestamp (auto)
└── INDEX on (user_id, created_at DESC)
```

---

## Decision 2: JWT Verification Strategy

**Question**: Middleware vs per-route decorator for JWT verification?

### Decision: FastAPI Dependency Injection (Middleware Pattern)

Use a reusable dependency function that extracts and verifies JWT, returning the authenticated user. Apply to all protected routes via dependency injection.

### Rationale

1. **Maintainability**: Single point of verification logic; changes propagate automatically.
2. **Testability**: Dependencies can be overridden in tests with mock users.
3. **FastAPI Idiom**: Dependency injection is the recommended FastAPI pattern for auth.
4. **Constitution Alignment**: Principle VI (Production-Minded Security) requires consistent enforcement at API boundary.

### Alternatives Considered

| Alternative | Rejected Because |
|-------------|------------------|
| Per-route decorator | Duplication; easy to forget on new routes |
| Global middleware | Less flexible; harder to exclude specific routes |
| Third-party auth library | Adds dependency; Better Auth issues JWTs externally |

### Implementation Pattern

```python
# Dependency function (pseudocode)
async def get_current_user(authorization: str = Header(...)) -> User:
    token = extract_bearer_token(authorization)
    payload = verify_jwt(token, secret=settings.JWT_SECRET)
    user_id = payload.get("sub")
    return User(id=user_id)

# Route usage
@router.get("/users/{user_id}/todos")
async def list_todos(user_id: UUID, current_user: User = Depends(get_current_user)):
    if user_id != current_user.id:
        raise HTTPException(403, "Cannot access other user's tasks")
    ...
```

---

## Decision 3: Environment Configuration

**Question**: python-dotenv vs system environment variables?

### Decision: python-dotenv with Pydantic Settings

Use `pydantic-settings` (BaseSettings) which automatically reads from environment variables and `.env` files. This provides type validation and works in both development and production.

### Rationale

1. **Developer Experience**: `.env` files are convenient for local development.
2. **Production Ready**: In production, real environment variables override `.env`.
3. **Type Safety**: Pydantic validates and coerces values (e.g., DATABASE_URL as PostgresDsn).
4. **Constitution Alignment**: Principle VI requires environment-based configuration with no hardcoded secrets.

### Alternatives Considered

| Alternative | Rejected Because |
|-------------|------------------|
| Raw os.environ | No type validation; verbose access |
| python-dotenv only | No type safety; manual parsing |
| Config files (YAML/JSON) | Risk of committing secrets; less 12-factor compliant |

### Configuration Pattern

```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    JWT_SECRET: str

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
```

### Required Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `DATABASE_URL` | Neon PostgreSQL connection string | `postgresql://user:pass@host/db?sslmode=require` |
| `JWT_SECRET` | Shared secret for JWT verification | `your-secret-key-min-32-chars` |

---

## Decision 4: Error Handling Strategy

**Question**: Standardized API responses vs custom messages?

### Decision: Standardized Error Response Schema

Use a consistent error response format across all endpoints with structured JSON containing error code, message, and optional details.

### Rationale

1. **Frontend Consistency**: Frontend can parse errors uniformly without special-casing.
2. **Debugging**: Structured errors are easier to log and monitor.
3. **User Experience**: Clear messages help users understand what went wrong (FR-020).
4. **HTTP Standards**: Use appropriate status codes as per REST best practices.

### Alternatives Considered

| Alternative | Rejected Because |
|-------------|------------------|
| Plain text errors | Hard to parse programmatically |
| FastAPI default errors | Inconsistent format between validation and application errors |
| Error codes only | Not user-friendly; requires lookup table |

### Error Response Schema

```json
{
  "error": {
    "code": "TASK_NOT_FOUND",
    "message": "The requested task does not exist",
    "details": {
      "task_id": "123e4567-e89b-12d3-a456-426614174000"
    }
  }
}
```

### HTTP Status Code Mapping

| Status | Code | When |
|--------|------|------|
| 400 | `VALIDATION_ERROR` | Invalid input data |
| 401 | `UNAUTHORIZED` | Missing/invalid/expired JWT |
| 403 | `FORBIDDEN` | User doesn't own resource |
| 404 | `NOT_FOUND` | Resource doesn't exist |
| 500 | `INTERNAL_ERROR` | Unexpected server error |
| 503 | `SERVICE_UNAVAILABLE` | Database unavailable |

---

## Decision 5: Database Connection Strategy

**Question**: How to handle Neon serverless connections efficiently?

### Decision: SQLModel with Connection Pooling via SQLAlchemy

Use SQLModel's built-in SQLAlchemy engine with connection pooling configured for serverless workloads.

### Rationale

1. **Neon Compatibility**: Neon supports standard PostgreSQL connections with pooling.
2. **Serverless Optimization**: Configure pool with `pool_pre_ping=True` to handle cold starts.
3. **SQLModel Integration**: SQLModel wraps SQLAlchemy; configuration is straightforward.
4. **Constitution Alignment**: Technology Constraints specify SQLModel as ORM.

### Connection Configuration

```python
from sqlmodel import create_engine, Session

engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,      # Handle stale connections
    pool_size=5,             # Reasonable for serverless
    max_overflow=10,         # Allow burst capacity
    pool_recycle=300,        # Recycle connections every 5 min
)

def get_session():
    with Session(engine) as session:
        yield session
```

---

## Decision 6: API Endpoint URL Structure

**Question**: Nested vs flat URL structure for user-scoped resources?

### Decision: User-Scoped Nested URLs

Use `/api/users/{user_id}/todos` pattern where user_id is in the path.

### Rationale

1. **Explicit Ownership**: URL clearly shows task belongs to a user.
2. **Security Verification**: Backend verifies path user_id matches JWT user_id.
3. **RESTful Design**: Resources are properly nested under their owner.
4. **Constitution Alignment**: Security Standards specify this exact pattern.

### URL Structure

```
GET    /api/users/{user_id}/todos           # List user's tasks
POST   /api/users/{user_id}/todos           # Create task
GET    /api/users/{user_id}/todos/{task_id} # Get single task
PUT    /api/users/{user_id}/todos/{task_id} # Update task
PATCH  /api/users/{user_id}/todos/{task_id} # Toggle status
DELETE /api/users/{user_id}/todos/{task_id} # Delete task
```

---

## Technology Stack Summary

| Component | Technology | Version |
|-----------|------------|---------|
| Language | Python | 3.11+ |
| Framework | FastAPI | 0.100+ |
| ORM | SQLModel | 0.0.14+ |
| Database | Neon PostgreSQL | Serverless |
| Validation | Pydantic | v2 (via SQLModel) |
| Settings | pydantic-settings | 2.0+ |
| Testing | pytest + httpx | Latest |
| Auth | JWT (Better Auth issued) | HS256 |

---

## Open Questions (None)

All technical decisions have been resolved. No NEEDS CLARIFICATION items remain.

---

## References

- [FastAPI Dependency Injection](https://fastapi.tiangolo.com/tutorial/dependencies/)
- [SQLModel Documentation](https://sqlmodel.tiangolo.com/)
- [Pydantic Settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/)
- [Neon Connection Pooling](https://neon.tech/docs/connect/connection-pooling)
- [JWT Best Practices](https://auth0.com/blog/a-look-at-the-latest-draft-for-jwt-bcp/)
