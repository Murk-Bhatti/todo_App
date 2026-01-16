# Database Setup Instructions for Neon PostgreSQL

## Problem
Your SQLModel tables (User, Task) are not being created in your Neon PostgreSQL database automatically.

## Solution
You need to run a database initialization script to create the tables.

## Steps to Create Tables

### Option 1: Using the init_db.py Script (Recommended)

1. **Save the init_db.py script** to your backend directory:
   ```
   todo_App/src/backend/init_db.py
   ```

2. **Make sure your .env file has the correct Neon database URL**:
   ```env
   DATABASE_URL=postgresql+asyncpg://username:password@host/database
   ```

3. **Activate your virtual environment**:
   ```bash
   # Windows
   .\venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

4. **Run the initialization script**:
   ```bash
   cd src/backend
   python init_db.py
   ```

   You should see output like:
   ```
   Creating database tables...
   Registered models: User, Task
   ✓ Database tables created successfully!
   
   Created tables:
     - user
     - task
   ```

### Option 2: Using Alembic for Migrations (Production-Ready)

If you want proper version-controlled migrations:

1. **Install Alembic**:
   ```bash
   pip install alembic
   ```

2. **Initialize Alembic**:
   ```bash
   cd src/backend
   alembic init alembic
   ```

3. **Configure Alembic** (`alembic/env.py`):
   ```python
   # Add at the top
   from app.database import engine
   from app.models.user import User
   from app.models.task import Task
   from sqlmodel import SQLModel
   
   # Replace target_metadata line
   target_metadata = SQLModel.metadata
   
   # Update the run_migrations_online function to use async
   # (See detailed config in separate file)
   ```

4. **Create initial migration**:
   ```bash
   alembic revision --autogenerate -m "Initial tables"
   ```

5. **Apply migration**:
   ```bash
   alembic upgrade head
   ```

### Option 3: Direct SQL (If Needed)

If the scripts don't work, you can create tables manually via SQL:

```sql
-- Connect to your Neon database and run:

CREATE TABLE "user" (
    id UUID PRIMARY KEY,
    email VARCHAR(255) NOT NULL UNIQUE,
    username VARCHAR(50) NOT NULL UNIQUE,
    hashed_password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL
);

CREATE TABLE task (
    id UUID PRIMARY KEY,
    user_id UUID NOT NULL REFERENCES "user"(id) ON DELETE CASCADE,
    title VARCHAR(200) NOT NULL,
    description VARCHAR(2000),
    is_completed BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL
);

CREATE INDEX idx_task_user_id ON task(user_id);
CREATE INDEX idx_task_is_completed ON task(is_completed);
```

## Verify Tables Were Created

### Option A: Using Neon Console
1. Go to https://console.neon.tech
2. Select your project
3. Go to "SQL Editor"
4. Run: `\dt` or `SELECT * FROM information_schema.tables WHERE table_schema = 'public';`

### Option B: Using the Script
```bash
python -c "from init_db import *; import asyncio; asyncio.run(engine.connect())"
```

### Option C: Using psql
```bash
psql "postgresql://username:password@host/database" -c "\dt"
```

## Troubleshooting

### Error: "relation does not exist"
- Tables haven't been created yet. Run `init_db.py`

### Error: "password authentication failed"
- Check your DATABASE_URL in .env
- Verify credentials in Neon dashboard

### Error: "database does not exist"
- Check the database name in your connection string
- Verify the database exists in Neon console

### Tables created but app doesn't work
- Restart your FastAPI server: `uvicorn app.main:app --reload`
- Check that DATABASE_URL points to production database, not test database

## Important Notes

1. **Test vs Production**: The tests use SQLite (in-memory), but your app uses PostgreSQL. Tables need to be created in both environments.

2. **Data Loss Warning**: If you run `python init_db.py --drop`, it will DELETE ALL TABLES AND DATA. Only use this for development/testing.

3. **Future Changes**: Whenever you modify your models (User, Task), you'll need to:
   - Either: Run migrations with Alembic (recommended)
   - Or: Manually update the database schema

## Next Steps After Creating Tables

1. Start your FastAPI server:
   ```bash
   cd src/backend
   uvicorn app.main:app --reload
   ```

2. Test the endpoints:
   ```bash
   # Health check
   curl http://localhost:8000/health
   
   # Register a user
   curl -X POST http://localhost:8000/api/auth/register \
     -H "Content-Type: application/json" \
     -d '{"email":"test@example.com","username":"testuser","password":"password123"}'
   ```

3. Verify data in Neon:
   ```sql
   SELECT * FROM "user";
   SELECT * FROM task;
   ```

## Quick Reference

**Create tables**: `python init_db.py`
**Drop all tables**: `python init_db.py --drop` (⚠️ dangerous!)
**Check tables exist**: Use Neon Console SQL Editor
**View connection**: Check `.env` DATABASE_URL
