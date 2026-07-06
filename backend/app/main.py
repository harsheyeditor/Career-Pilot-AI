"""
CareerPilot AI — FastAPI Application Entry Point

Architecture (PROJECT_MEMORY.md §57):
    User → Frontend → API → Validation → Business Service
         → ML Engine → Knowledge Engine → Merge → Response

Sprint 0: Health endpoints only. No business logic.
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1 import router as api_router
from app.core.config import settings
from app.core.logging import logger
from app.database.session import create_tables
from app.core.middleware import RequestIDMiddleware
from app.schemas.response import success_response, error_response


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan — startup and shutdown events."""
    # Startup
    logger.info(f"Starting {settings.app_name} v{settings.app_version}")
    logger.info(f"Environment: {settings.env}")
    create_tables()
    logger.info("Database tables verified.")
    
    from app.ml.model_registry import initialize_registry
    try:
        initialize_registry()
        logger.info("ML Model Registry initialized.")
    except Exception as e:
        logger.warning(f"Failed to initialize ML models: {e}")
        
    yield
    # Shutdown
    logger.info(f"{settings.app_name} shutting down.")


def create_app() -> FastAPI:
    """
    Application factory — creates and configures the FastAPI instance.

    Returns:
        FastAPI: Configured application instance.
    """
    app = FastAPI(
        title="CareerPilot AI API",
        version="0.1.0-alpha",
        description=(
            "Backend API for the Career Intelligence Platform\n\n"
            "Answers three questions:\n"
            "1. Where am I today?\n"
            "2. Where do I want to go?\n"
            "3. How do I get there?"
        ),
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json",
        debug=settings.debug,
        lifespan=lifespan,
    )

    # ─── CORS ───────────────────────────────────────────────
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.origins_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    app.add_middleware(RequestIDMiddleware)

    # ─── Routers ─────────────────────────────────────────────
    app.include_router(api_router, prefix="/api/v1")

    # ─── Global Exception Handler ─────────────────────────────
    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        logger.error(f"Unhandled exception: {exc}", exc_info=True)
        return JSONResponse(
            status_code=500,
            content=error_response(message="Internal Server Error", errors=[str(exc)])
        )

    # ─── Root Endpoints ───────────────────────────────────────
    @app.get("/", summary="Welcome", tags=["System"])
    async def root() -> dict:
        """Root endpoint — welcome message."""
        return success_response(
            message=f"Welcome to {settings.app_name} API",
            data={
                "version": settings.app_version,
                "docs": "/docs",
                "health": "/health",
                "api": "/api/v1/status",
            }
        )

    @app.get("/health", summary="Health Check", tags=["System"])
    async def health() -> dict:
        """
        Health check endpoint.

        Returns database connectivity status and application health.
        """
        from app.database.session import engine
        from sqlalchemy import text

        db_status = "unhealthy"
        try:
            with engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            db_status = "healthy"
        except Exception as e:
            logger.error(f"Database health check failed: {e}")

        is_healthy = db_status == "healthy"

        data = {
            "status": "healthy" if is_healthy else "degraded",
            "version": settings.app_version,
            "environment": settings.env,
            "database": db_status,
        }

        if is_healthy:
            return success_response(message="System is healthy", data=data)
        else:
            return error_response(message="System degraded", errors=["Database connectivity issue"])

    return app


app = create_app()
