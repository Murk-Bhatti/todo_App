"""
Database initialization script to create tables in Neon PostgreSQL.

Run this script to create all tables defined in your SQLModel models.
"""
import asyncio
from sqlmodel import SQLModel

from app.database import engine
from app.models.user import User
from app.models.task import Task


async def init_db():
    """Create all tables in the database."""
    print("Creating database tables...")
    
    # Import all models to ensure they're registered with SQLModel
    print(f"Registered models: User, Task")
    
    # Create all tables
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)
    
    print("✓ Database tables created successfully!")
    print("\nCreated tables:")
    print("  - user")
    print("  - task")


async def drop_all_tables():
    """Drop all tables (use with caution!)"""
    print("WARNING: Dropping all tables...")
    
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.drop_all)
    
    print("✓ All tables dropped")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--drop":
        print("⚠️  DROP MODE: This will delete all tables and data!")
        response = input("Are you sure? Type 'yes' to confirm: ")
        if response.lower() == 'yes':
            asyncio.run(drop_all_tables())
        else:
            print("Aborted.")
    else:
        asyncio.run(init_db())
