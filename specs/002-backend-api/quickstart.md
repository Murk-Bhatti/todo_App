# Quickstart: Core Backend & Data Persistence

**Feature Branch**: `002-backend-api`
**Date**: 2026-01-14

## Prerequisites

- Python 3.11+
- Neon PostgreSQL account with database provisioned
- Better Auth JWT secret (shared with frontend)

## Environment Setup

1. **Create `.env` file** in `src/backend/`:

```env
DATABASE_URL=postgresql://user:password@ep-xxx.us-east-2.aws.neon.tech/neondb?sslmode=require
JWT_SECRET=your-shared-secret-key-minimum-32-characters
```

2. **Install dependencies**:

```bash
cd src/backend
pip install -r requirements.txt
```

## Project Structure

```
src/backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app entry point
│   ├── api/
│   │   ├── __init__.py
│   │   ├── deps.py          # Dependency injection (auth)
│   │   └── todos.py         # Task endpoints
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py        # Pydantic settings
│   │   ├── database.py      # SQLModel engine/session
│   │   └── security.py      # JWT verification
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py          # Task SQLModel
│   └── schemas/
│       ├── __init__.py
│       ├── task.py          # Request/response schemas
│       └── error.py         # Error response schema
├── tests/
│   ├── __init__.py
│   ├── conftest.py          # Test fixtures
│   ├── test_tasks.py        # Task endpoint tests
│   └── test_auth.py         # Auth middleware tests
└── requirements.txt
```

## Running the Application

```bash
cd src/backend
uvicorn app.main:app --reload --port 8000
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/users/{user_id}/todos` | List all tasks |
| POST | `/api/users/{user_id}/todos` | Create a task |
| GET | `/api/users/{user_id}/todos/{task_id}` | Get a task |
| PUT | `/api/users/{user_id}/todos/{task_id}` | Update a task |
| PATCH | `/api/users/{user_id}/todos/{task_id}` | Toggle completion |
| DELETE | `/api/users/{user_id}/todos/{task_id}` | Delete a task |
| GET | `/api/health` | Health check (no auth) |

## Testing with cURL

### Health Check (No Auth)

```bash
curl http://localhost:8000/api/health
```

### Create a Task

```bash
curl -X POST http://localhost:8000/api/users/{USER_ID}/todos \
  -H "Authorization: Bearer {JWT_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "description": "Milk, eggs, bread"}'
```

### List Tasks

```bash
curl http://localhost:8000/api/users/{USER_ID}/todos \
  -H "Authorization: Bearer {JWT_TOKEN}"
```

### Update a Task

```bash
curl -X PUT http://localhost:8000/api/users/{USER_ID}/todos/{TASK_ID} \
  -H "Authorization: Bearer {JWT_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy organic groceries"}'
```

### Toggle Completion

```bash
curl -X PATCH http://localhost:8000/api/users/{USER_ID}/todos/{TASK_ID} \
  -H "Authorization: Bearer {JWT_TOKEN}"
```

### Delete a Task

```bash
curl -X DELETE http://localhost:8000/api/users/{USER_ID}/todos/{TASK_ID} \
  -H "Authorization: Bearer {JWT_TOKEN}"
```

## Running Tests

```bash
cd src/backend
pytest -v
```

### Test Coverage

```bash
pytest --cov=app --cov-report=term-missing
```

## Common Errors

| Status | Code | Cause | Solution |
|--------|------|-------|----------|
| 401 | UNAUTHORIZED | Missing/invalid JWT | Check Authorization header |
| 403 | FORBIDDEN | User ID mismatch | Use your own user_id in URL |
| 404 | NOT_FOUND | Task doesn't exist | Check task_id |
| 400 | VALIDATION_ERROR | Invalid input | Check request body format |
| 503 | SERVICE_UNAVAILABLE | DB connection failed | Check DATABASE_URL |

## Database Migrations

The database schema is created automatically on first run. For production, use Alembic:

```bash
# Initialize migrations (one-time)
alembic init migrations

# Create migration
alembic revision --autogenerate -m "Initial schema"

# Apply migration
alembic upgrade head
```

## OpenAPI Documentation

Once running, access interactive docs at:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Validation Checklist

- [ ] Health endpoint returns `{"status": "healthy"}`
- [ ] Create task returns 201 with task data
- [ ] List tasks returns only authenticated user's tasks
- [ ] Update task persists changes
- [ ] Toggle completion changes `is_completed`
- [ ] Delete task removes it from list
- [ ] Invalid JWT returns 401
- [ ] Wrong user_id returns 403
- [ ] Non-existent task returns 404
