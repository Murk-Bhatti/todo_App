"""Database configuration and session management."""

from typing import Generator

from sqlmodel import Session, SQLModel, create_engine

from .config import settings


def _create_engine():
    """Create database engine with appropriate settings based on database type."""
    db_url = settings.DATABASE_URL

    # SQLite doesn't support connection pooling options
    if db_url.startswith("sqlite"):
        return create_engine(
            db_url,
            connect_args={"check_same_thread": False},
        )

    # PostgreSQL (Neon) with connection pooling optimized for serverless
    return create_engine(
        db_url,
        pool_pre_ping=True,  # Handle stale connections (important for Neon)
        pool_size=5,  # Reasonable for serverless workloads
        max_overflow=10,  # Allow burst capacity
        pool_recycle=300,  # Recycle connections every 5 minutes
    )


engine = _create_engine()


def create_db_and_tables() -> None:
    """Create all database tables."""
    SQLModel.metadata.create_all(engine)


def get_session() -> Generator[Session, None, None]:
    """Dependency that provides a database session."""
    with Session(engine) as session:
        yield session
