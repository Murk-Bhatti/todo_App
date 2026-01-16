"""JWT verification and security utilities."""

from typing import Any

from jose import JWTError, jwt

from .config import settings


class TokenError(Exception):
    """Exception raised for token verification failures."""

    def __init__(self, message: str = "Invalid or expired token"):
        self.message = message
        super().__init__(self.message)


def decode_token(token: str) -> dict[str, Any]:
    """
    Decode a JWT token without verification.

    Args:
        token: The JWT token string

    Returns:
        The decoded token payload

    Raises:
        TokenError: If token cannot be decoded
    """
    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET,
            algorithms=[settings.JWT_ALGORITHM],
            options={"verify_exp": True},
        )
        return payload
    except JWTError as e:
        raise TokenError(f"Token decode failed: {str(e)}")


def verify_jwt(token: str) -> dict[str, Any]:
    """
    Verify a JWT token and return its payload.

    Args:
        token: The JWT token string

    Returns:
        The verified token payload containing user claims

    Raises:
        TokenError: If token is invalid, expired, or signature fails
    """
    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET,
            algorithms=[settings.JWT_ALGORITHM],
            options={"verify_exp": True, "verify_signature": True},
        )

        # Ensure required claims exist
        if "sub" not in payload:
            raise TokenError("Token missing 'sub' claim")

        return payload
    except JWTError as e:
        raise TokenError(f"Token verification failed: {str(e)}")


def extract_user_id(token: str) -> str:
    """
    Extract user ID from a verified JWT token.

    Args:
        token: The JWT token string

    Returns:
        The user ID from the token's 'sub' claim

    Raises:
        TokenError: If token is invalid or missing user ID
    """
    payload = verify_jwt(token)
    return payload["sub"]
