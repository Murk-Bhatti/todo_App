---
name: backend-skill
description: Generate backend routes, handle requests/responses, and connect to the database. Use for REST API development with FastAPI and SQLModel.
---

# Backend Skill

## Instructions

1. **Route Generation**
   - Define CRUD endpoints for entities
   - Use RESTful conventions (GET, POST, PUT, DELETE)
   - Separate route modules per resource

2. **Request/Response Handling**
   - Parse and validate incoming requests
   - Return proper HTTP status codes and structured JSON
   - Handle errors and edge cases gracefully

3. **Database Connection**
   - Define SQLModel models
   - Configure session and connection with Neon DB
   - Ensure safe, transactional operations

## Best Practices
- Keep route handlers focused and modular
- Validate all inputs
- Avoid business logic in route definitions
- Use environment-based configuration
- Maintain clear, readable project structure

## Example Structure
```python
# routes/todo.py
from fastapi import APIRouter, HTTPException
from models import Todo, get_db_session

router = APIRouter()

@router.post("/todos")
def create_todo(todo: Todo, session=Depends(get_db_session)):
    session.add(todo)
    session.commit()
    return todo
