# Quick Start: Create Tables in Neon Database

## Fastest Method (No Extra Dependencies)

1. **Copy `init_db.py` to your backend directory**
2. **Check your `.env` has the correct DATABASE_URL**
3. **Run**:
   ```bash
   cd src/backend
   python init_db.py
   ```

✅ Done! Tables created.

---

## What Gets Created

### User Table
- id (UUID, Primary Key)
- email (VARCHAR 255, Unique)
- username (VARCHAR 50, Unique)  
- hashed_password (VARCHAR 255)
- created_at (TIMESTAMP WITH TIMEZONE)

### Task Table
- id (UUID, Primary Key)
- user_id (UUID, Foreign Key → user.id)
- title (VARCHAR 200)
- description (VARCHAR 2000, Optional)
- is_completed (BOOLEAN, Default: False)
- created_at (TIMESTAMP WITH TIMEZONE)

---

## Verify Tables Exist

### Method 1: Neon Console
1. Go to https://console.neon.tech
2. Select your project → SQL Editor
3. Run: `\dt`

### Method 2: Python
```python
# Quick check script
import asyncio
from sqlalchemy import text
from app.database import engine

async def check_tables():
    async with engine.connect() as conn:
        result = await conn.execute(text(
            "SELECT tablename FROM pg_tables WHERE schemaname = 'public'"
        ))
        tables = [row[0] for row in result]
        print("Tables:", tables)

asyncio.run(check_tables())
```

---

## Test Your Setup

```bash
# 1. Start server
uvicorn app.main:app --reload

# 2. Register a user
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","username":"test","password":"test123"}'

# 3. Login
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"test","password":"test123"}'

# 4. Create a task (use token from login)
curl -X POST http://localhost:8000/api/tasks \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -d '{"title":"My first task","description":"Test task"}'
```

---

## Common Issues

| Problem | Solution |
|---------|----------|
| "relation does not exist" | Run `python init_db.py` |
| "password authentication failed" | Check DATABASE_URL in `.env` |
| Tables not showing in Neon | Make sure you're connected to the right database |
| Tests pass but app fails | Tables in SQLite (test) but not PostgreSQL (app) |

---

## Production vs Development

**Tests**: Use SQLite in-memory database
- No setup needed
- Fast
- Isolated

**Development/Production**: Use Neon PostgreSQL
- Requires table creation
- Persistent data
- Run `init_db.py` once

---

## Need Version Control?

Use Alembic for production:
```bash
pip install alembic
alembic init alembic
# Configure env.py (see ALEMBIC_SETUP.md)
alembic revision --autogenerate -m "Initial"
alembic upgrade head
```

Benefits: Track changes, rollback, team sync
