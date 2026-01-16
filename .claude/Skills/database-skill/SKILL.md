---
name: database-skill
description: Create tables, migrations, and design database schemas. Use for backend and full-stack applications.
---

# Database Skill

## Instructions

1. **Schema Design**
   - Define entities and relationships
   - Identify primary and foreign keys
   - Normalize tables where appropriate

2. **Table Creation**
   - Use SQLModel or SQLAlchemy models
   - Ensure field types match requirements
   - Add constraints (unique, not null) as needed

3. **Migrations**
   - Create migration scripts for schema changes
   - Version-control migrations
   - Test migrations on local DB

## Best Practices
- Keep schema clear and modular
- Avoid redundant columns
- Use consistent naming conventions
- Plan for scalability and future features

## Example Structure
```python
from sqlmodel import SQLModel, Field

class Todo(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    title: str
    completed: bool = False
