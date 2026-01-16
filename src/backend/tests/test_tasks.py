"""Tests for task CRUD endpoints."""

import pytest
from fastapi.testclient import TestClient


class TestCreateTask:
    """Tests for POST /api/users/{user_id}/todos"""

    def test_create_task_success(
        self, client: TestClient, test_user_id: str, auth_headers: dict
    ):
        """Test creating a task with valid data."""
        response = client.post(
            f"/api/users/{test_user_id}/todos",
            json={"title": "Buy groceries", "description": "Milk, eggs, bread"},
            headers=auth_headers,
        )
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Buy groceries"
        assert data["description"] == "Milk, eggs, bread"
        assert data["is_completed"] is False
        assert data["user_id"] == test_user_id
        assert "id" in data
        assert "created_at" in data

    def test_create_task_title_only(
        self, client: TestClient, test_user_id: str, auth_headers: dict
    ):
        """Test creating a task with only title (no description)."""
        response = client.post(
            f"/api/users/{test_user_id}/todos",
            json={"title": "Simple task"},
            headers=auth_headers,
        )
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Simple task"
        assert data["description"] is None

    def test_create_task_missing_title(
        self, client: TestClient, test_user_id: str, auth_headers: dict
    ):
        """Test creating a task without title returns 400."""
        response = client.post(
            f"/api/users/{test_user_id}/todos",
            json={"description": "No title provided"},
            headers=auth_headers,
        )
        assert response.status_code == 400
        assert response.json()["error"]["code"] == "VALIDATION_ERROR"

    def test_create_task_no_auth(self, client: TestClient, test_user_id: str):
        """Test creating a task without auth returns 401."""
        response = client.post(
            f"/api/users/{test_user_id}/todos",
            json={"title": "Test"},
        )
        assert response.status_code == 401
        assert response.json()["error"]["code"] == "UNAUTHORIZED"


class TestListTasks:
    """Tests for GET /api/users/{user_id}/todos"""

    def test_list_tasks_empty(
        self, client: TestClient, test_user_id: str, auth_headers: dict
    ):
        """Test listing tasks when none exist returns empty list."""
        response = client.get(
            f"/api/users/{test_user_id}/todos",
            headers=auth_headers,
        )
        assert response.status_code == 200
        data = response.json()
        assert data["tasks"] == []
        assert data["count"] == 0

    def test_list_tasks_returns_user_tasks(
        self, client: TestClient, test_user_id: str, auth_headers: dict
    ):
        """Test listing tasks returns only authenticated user's tasks."""
        # Create tasks
        client.post(
            f"/api/users/{test_user_id}/todos",
            json={"title": "Task 1"},
            headers=auth_headers,
        )
        client.post(
            f"/api/users/{test_user_id}/todos",
            json={"title": "Task 2"},
            headers=auth_headers,
        )

        response = client.get(
            f"/api/users/{test_user_id}/todos",
            headers=auth_headers,
        )
        assert response.status_code == 200
        data = response.json()
        assert data["count"] == 2
        assert len(data["tasks"]) == 2

    def test_list_tasks_user_isolation(
        self,
        client: TestClient,
        test_user_id: str,
        other_user_id: str,
        auth_headers: dict,
        other_auth_headers: dict,
    ):
        """Test that User A cannot see User B's tasks."""
        # User A creates a task
        client.post(
            f"/api/users/{test_user_id}/todos",
            json={"title": "User A's task"},
            headers=auth_headers,
        )

        # User B creates a task
        client.post(
            f"/api/users/{other_user_id}/todos",
            json={"title": "User B's task"},
            headers=other_auth_headers,
        )

        # User A lists their tasks - should only see their own
        response = client.get(
            f"/api/users/{test_user_id}/todos",
            headers=auth_headers,
        )
        assert response.status_code == 200
        data = response.json()
        assert data["count"] == 1
        assert data["tasks"][0]["title"] == "User A's task"


class TestGetTask:
    """Tests for GET /api/users/{user_id}/todos/{task_id}"""

    def test_get_task_success(
        self, client: TestClient, test_user_id: str, auth_headers: dict
    ):
        """Test getting a specific task."""
        # Create task
        create_response = client.post(
            f"/api/users/{test_user_id}/todos",
            json={"title": "Test task"},
            headers=auth_headers,
        )
        task_id = create_response.json()["id"]

        # Get task
        response = client.get(
            f"/api/users/{test_user_id}/todos/{task_id}",
            headers=auth_headers,
        )
        assert response.status_code == 200
        assert response.json()["id"] == task_id

    def test_get_task_not_found(
        self, client: TestClient, test_user_id: str, auth_headers: dict
    ):
        """Test getting a non-existent task returns 404."""
        fake_id = "00000000-0000-0000-0000-000000000000"
        response = client.get(
            f"/api/users/{test_user_id}/todos/{fake_id}",
            headers=auth_headers,
        )
        assert response.status_code == 404
        assert response.json()["error"]["code"] == "NOT_FOUND"


class TestUpdateTask:
    """Tests for PUT /api/users/{user_id}/todos/{task_id}"""

    def test_update_task_title(
        self, client: TestClient, test_user_id: str, auth_headers: dict
    ):
        """Test updating task title."""
        # Create task
        create_response = client.post(
            f"/api/users/{test_user_id}/todos",
            json={"title": "Original title"},
            headers=auth_headers,
        )
        task_id = create_response.json()["id"]

        # Update task
        response = client.put(
            f"/api/users/{test_user_id}/todos/{task_id}",
            json={"title": "Updated title"},
            headers=auth_headers,
        )
        assert response.status_code == 200
        assert response.json()["title"] == "Updated title"

    def test_update_task_forbidden(
        self,
        client: TestClient,
        test_user_id: str,
        other_user_id: str,
        auth_headers: dict,
        other_auth_headers: dict,
    ):
        """Test that User B cannot update User A's task."""
        # User A creates a task
        create_response = client.post(
            f"/api/users/{test_user_id}/todos",
            json={"title": "User A's task"},
            headers=auth_headers,
        )
        task_id = create_response.json()["id"]

        # User B tries to update - should fail
        response = client.put(
            f"/api/users/{test_user_id}/todos/{task_id}",
            json={"title": "Hacked!"},
            headers=other_auth_headers,
        )
        assert response.status_code == 403
        assert response.json()["error"]["code"] == "FORBIDDEN"


class TestToggleTask:
    """Tests for PATCH /api/users/{user_id}/todos/{task_id}"""

    def test_toggle_task_complete(
        self, client: TestClient, test_user_id: str, auth_headers: dict
    ):
        """Test toggling task from incomplete to complete."""
        # Create task (default incomplete)
        create_response = client.post(
            f"/api/users/{test_user_id}/todos",
            json={"title": "Test task"},
            headers=auth_headers,
        )
        task_id = create_response.json()["id"]
        assert create_response.json()["is_completed"] is False

        # Toggle to complete
        response = client.patch(
            f"/api/users/{test_user_id}/todos/{task_id}",
            headers=auth_headers,
        )
        assert response.status_code == 200
        assert response.json()["is_completed"] is True

    def test_toggle_task_incomplete(
        self, client: TestClient, test_user_id: str, auth_headers: dict
    ):
        """Test toggling task from complete back to incomplete."""
        # Create and toggle to complete
        create_response = client.post(
            f"/api/users/{test_user_id}/todos",
            json={"title": "Test task"},
            headers=auth_headers,
        )
        task_id = create_response.json()["id"]
        client.patch(f"/api/users/{test_user_id}/todos/{task_id}", headers=auth_headers)

        # Toggle back to incomplete
        response = client.patch(
            f"/api/users/{test_user_id}/todos/{task_id}",
            headers=auth_headers,
        )
        assert response.status_code == 200
        assert response.json()["is_completed"] is False


class TestDeleteTask:
    """Tests for DELETE /api/users/{user_id}/todos/{task_id}"""

    def test_delete_task_success(
        self, client: TestClient, test_user_id: str, auth_headers: dict
    ):
        """Test deleting a task."""
        # Create task
        create_response = client.post(
            f"/api/users/{test_user_id}/todos",
            json={"title": "Task to delete"},
            headers=auth_headers,
        )
        task_id = create_response.json()["id"]

        # Delete task
        response = client.delete(
            f"/api/users/{test_user_id}/todos/{task_id}",
            headers=auth_headers,
        )
        assert response.status_code == 204

        # Verify task is gone
        get_response = client.get(
            f"/api/users/{test_user_id}/todos/{task_id}",
            headers=auth_headers,
        )
        assert get_response.status_code == 404

    def test_delete_task_not_found(
        self, client: TestClient, test_user_id: str, auth_headers: dict
    ):
        """Test deleting a non-existent task returns 404."""
        fake_id = "00000000-0000-0000-0000-000000000000"
        response = client.delete(
            f"/api/users/{test_user_id}/todos/{fake_id}",
            headers=auth_headers,
        )
        assert response.status_code == 404


class TestHealthCheck:
    """Tests for GET /api/health"""

    def test_health_check(self, client: TestClient):
        """Test health check endpoint (no auth required)."""
        response = client.get("/api/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "database" in data
