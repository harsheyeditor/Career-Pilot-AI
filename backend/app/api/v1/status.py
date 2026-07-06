"""
CareerPilot AI — API v1: Status Endpoint
Sprint 0 status endpoint — no business logic.
"""

from fastapi import APIRouter

from app.schemas.response import success_response
from app.core.config import settings

router = APIRouter()


@router.get("", summary="API v1 Status", tags=["System"])
async def get_status() -> dict:
    """
    Returns the current status of the v1 API.

    Returns:
        dict: API version, name, and status information.
    """
    return success_response(
        data={
            "api_version": "v1",
            "app_name": settings.app_name,
            "app_version": settings.app_version,
            "environment": settings.env,
            "status": "operational",
        },
        message="API v1 is operational",
    )
