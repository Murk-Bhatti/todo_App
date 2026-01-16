"""Tests for authentication middleware."""

import pytest
from fastapi.testclient import TestClient


class TestAuthentication:
    """Tests for JWT authentication."""

    def test_missing_auth_header(self, client: TestClient, test_user_id: str):
        """Test request without Authorization header returns 401."""
        response = client.get(f"/api/users/{test_user_id}/todos")
        assert response.status_code == 401
        assert response.json()["error"]["code"] == "UNAUTHORIZED"
        assert "Authorization header" in response.json()["error"]["message"]

    def test_invalid_auth_format(self, client: TestClient, test_user_id: str):
        """Test request with invalid Authorization format returns 401."""
        response = client.get(
            f"/api/users/{test_user_id}/todos",
            headers={"Authorization": "InvalidFormat token123"},
        )
        assert response.status_code == 401
        assert response.json()["error"]["code"] == "UNAUTHORIZED"
        assert "Bearer" in response.json()["error"]["message"]

    def test_expired_token(
        self, client: TestClient, test_user_id: str, expired_auth_headers: dict
    ):
        """Test request with expired JWT returns 401."""
        response = client.get(
            f"/api/users/{test_user_id}/todos",
            headers=expired_auth_headers,
        )
        assert response.status_code == 401
        assert response.json()["error"]["code"] == "UNAUTHORIZED"

    def test_malformed_token(self, client: TestClient, test_user_id: str):
        """Test request with malformed JWT returns 401."""
        response = client.get(
            f"/api/users/{test_user_id}/todos",
            headers={"Authorization": "Bearer not.a.valid.jwt.token"},
        )
        assert response.status_code == 401
        assert response.json()["error"]["code"] == "UNAUTHORIZED"


class TestUserIsolation:
    """Tests for user data isolation."""

    def test_cross_user_list_forbidden(
        self,
        client: TestClient,
        test_user_id: str,
        other_user_id: str,
        auth_headers: dict,
    ):
        """Test User A cannot list User B's tasks via path manipulation."""
        # User A tries to access User B's endpoint
        response = client.get(
            f"/api/users/{other_user_id}/todos",
            headers=auth_headers,  # User A's token
        )
        assert response.status_code == 403
        assert response.json()["error"]["code"] == "FORBIDDEN"

    def test_cross_user_create_forbidden(
        self,
        client: TestClient,
        test_user_id: str,
        other_user_id: str,
        auth_headers: dict,
    ):
        """Test User A cannot create tasks for User B."""
        response = client.post(
            f"/api/users/{other_user_id}/todos",
            json={"title": "Attempted cross-user create"},
            headers=auth_headers,  # User A's token
        )
        assert response.status_code == 403
        assert response.json()["error"]["code"] == "FORBIDDEN"

    def test_cross_user_update_forbidden(
        self,
        client: TestClient,
        test_user_id: str,
        other_user_id: str,
        auth_headers: dict,
        other_auth_headers: dict,
    ):
        """Test User A cannot update User B's tasks."""
        # User B creates a task
        create_response = client.post(
            f"/api/users/{other_user_id}/todos",
            json={"title": "User B's task"},
            headers=other_auth_headers,
        )
        task_id = create_response.json()["id"]

        # User A tries to update via their own user_id path (should fail)
        response = client.put(
            f"/api/users/{test_user_id}/todos/{task_id}",
            json={"title": "Hacked!"},
            headers=auth_headers,
        )
        # This will return 404 because task doesn't belong to User A
        # or 403 depending on check order - both are acceptable
        assert response.status_code in [403, 404]

    def test_cross_user_delete_forbidden(
        self,
        client: TestClient,
        test_user_id: str,
        other_user_id: str,
        auth_headers: dict,
        other_auth_headers: dict,
    ):
        """Test User A cannot delete User B's tasks."""
        # User B creates a task
        create_response = client.post(
            f"/api/users/{other_user_id}/todos",
            json={"title": "User B's task"},
            headers=other_auth_headers,
        )
        task_id = create_response.json()["id"]

        # User A tries to delete
        response = client.delete(
            f"/api/users/{test_user_id}/todos/{task_id}",
            headers=auth_headers,
        )
        # Should fail with 403 or 404
        assert response.status_code in [403, 404]
