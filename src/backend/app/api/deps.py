"""API dependencies for authentication and database access."""

from typing import Annotated
from uuid import UUID

from fastapi import Depends, Header, HTTPException, status

from ..core.security import TokenError, verify_jwt


class AuthenticatedUser:
    """Represents an authenticated user from JWT token."""

    def __init__(self, user_id: UUID):
        self.id = user_id

    def __repr__(self) -> str:
        return f"AuthenticatedUser(id={self.id})"


def get_current_user(
    authorization: Annotated[str | None, Header()] = None,
) -> AuthenticatedUser:
    """
    Dependency that extracts and verifies JWT from Authorization header.

    Args:
        authorization: The Authorization header value (Bearer <token>)

    Returns:
        AuthenticatedUser with the user's ID from the token

    Raises:
        HTTPException 401: If token is missing, invalid, or expired
    """
    if not authorization:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "error": {
                    "code": "UNAUTHORIZED",
                    "message": "Authorization header is required",
                }
            },
        )

    # Extract Bearer token
    parts = authorization.split()
    if len(parts) != 2 or parts[0].lower() != "bearer":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "error": {
                    "code": "UNAUTHORIZED",
                    "message": "Invalid authorization header format. Use: Bearer <token>",
                }
            },
        )

    token = parts[1]

    try:
        payload = verify_jwt(token)
        user_id = UUID(payload["sub"])
        return AuthenticatedUser(user_id=user_id)
    except TokenError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "error": {
                    "code": "UNAUTHORIZED",
                    "message": str(e.message),
                }
            },
        )
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "error": {
                    "code": "UNAUTHORIZED",
                    "message": "Invalid user ID format in token",
                }
            },
        )


# Type alias for dependency injection
CurrentUser = Annotated[AuthenticatedUser, Depends(get_current_user)]
