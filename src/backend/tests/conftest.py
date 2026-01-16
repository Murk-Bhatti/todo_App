"""Test fixtures and configuration."""

import os
from datetime import datetime, timedelta, timezone
from typing import Generator
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient
from jose import jwt
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

# Set test environment variables before importing app
os.environ["DATABASE_URL"] = "sqlite://"
os.environ["JWT_SECRET"] = "test-secret-key-for-testing-only-32chars"
os.environ["JWT_ALGORITHM"] = "HS256"

from app.core.config import settings
from app.core.database import get_session
from app.main import app


@pytest.fixture(name="session")
def session_fixture() -> Generator[Session, None, None]:
    """Create a test database session."""
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session


@pytest.fixture(name="client")
def client_fixture(session: Session) -> Generator[TestClient, None, None]:
    """Create a test client with overridden dependencies."""

    def get_session_override() -> Generator[Session, None, None]:
        yield session

    app.dependency_overrides[get_session] = get_session_override
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()


@pytest.fixture
def test_user_id() -> str:
    """Generate a test user ID."""
    return str(uuid4())


@pytest.fixture
def other_user_id() -> str:
    """Generate another test user ID for isolation tests."""
    return str(uuid4())


def create_test_jwt(user_id: str, expired: bool = False) -> str:
    """Create a test JWT token."""
    now = datetime.now(timezone.utc)
    exp = now + timedelta(hours=-1 if expired else 1)
    payload = {
        "sub": user_id,
        "exp": exp,
        "iat": now,
    }
    return jwt.encode(payload, settings.JWT_SECRET, algorithm=settings.JWT_ALGORITHM)


@pytest.fixture
def auth_headers(test_user_id: str) -> dict[str, str]:
    """Create authorization headers with valid JWT."""
    token = create_test_jwt(test_user_id)
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def other_auth_headers(other_user_id: str) -> dict[str, str]:
    """Create authorization headers for another user."""
    token = create_test_jwt(other_user_id)
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def expired_auth_headers(test_user_id: str) -> dict[str, str]:
    """Create authorization headers with expired JWT."""
    token = create_test_jwt(test_user_id, expired=True)
    return {"Authorization": f"Bearer {token}"}
