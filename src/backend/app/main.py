"""FastAPI application entry point."""

from contextlib import asynccontextmanager
from typing import Any

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError

from .api.todos import router as todos_router
from .core.database import create_db_and_tables, engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler for startup/shutdown events."""
    # Startup: Create database tables
    create_db_and_tables()
    yield
    # Shutdown: Dispose of engine connections
    engine.dispose()


app = FastAPI(
    title="Todo Backend API",
    description="RESTful API for the Todo Full-Stack Web Application",
    version="1.0.0",
    lifespan=lifespan,
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Global exception handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(
    request: Request, exc: HTTPException
) -> JSONResponse:
    """Handle HTTPException to return standardized error format."""
    # If detail is already in our error format, extract it
    if isinstance(exc.detail, dict) and "error" in exc.detail:
        content = exc.detail
    else:
        # Wrap simple string details in our error format
        content = {
            "error": {
                "code": "HTTP_ERROR",
                "message": str(exc.detail) if exc.detail else "An error occurred",
            }
        }
    return JSONResponse(
        status_code=exc.status_code,
        content=content,
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    """Handle request validation errors with standardized format."""
    errors = exc.errors()
    first_error = errors[0] if errors else {}

    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "error": {
                "code": "VALIDATION_ERROR",
                "message": first_error.get("msg", "Validation failed"),
                "details": {
                    "field": ".".join(str(loc) for loc in first_error.get("loc", [])),
                    "type": first_error.get("type", "unknown"),
                },
            }
        },
    )


@app.exception_handler(SQLAlchemyError)
async def database_exception_handler(
    request: Request, exc: SQLAlchemyError
) -> JSONResponse:
    """Handle database errors with 503 Service Unavailable."""
    return JSONResponse(
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        content={
            "error": {
                "code": "SERVICE_UNAVAILABLE",
                "message": "Database service is temporarily unavailable",
            }
        },
    )


# Health check endpoint (no auth required)
@app.get("/api/health", tags=["system"])
async def health_check() -> dict[str, Any]:
    """
    Health check endpoint.

    Returns service health status and database connection state.
    """
    # Test database connection
    db_status = "connected"
    try:
        from sqlalchemy import text
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
    except Exception:
        db_status = "disconnected"

    return {
        "status": "healthy",
        "database": db_status,
    }


# Register routers
app.include_router(todos_router, prefix="/api")
