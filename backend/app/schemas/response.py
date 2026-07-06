"""
CareerPilot AI — Standard API Response Schema
All API endpoints must use this response format (PROJECT_MEMORY.md §66).
"""

from typing import Any, Generic, Optional, TypeVar

from pydantic import BaseModel

DataT = TypeVar("DataT")


class APIResponse(BaseModel, Generic[DataT]):
    """
    Standard API response wrapper.

    Every endpoint in CareerPilot AI returns this structure:
    {
        "success": true,
        "message": "...",
        "data": {},
        "errors": []
    }
    """

    success: bool
    message: str
    data: Optional[DataT] = None
    errors: list[str] = []
    timestamp: str
    request_id: str


class ErrorResponse(BaseModel):
    """Standard error response."""

    success: bool = False
    message: str
    data: None = None
    errors: list[str] = []
    timestamp: str
    request_id: str


from datetime import datetime, timezone

def get_request_id():
    import contextvars
    from uuid import uuid4
    try:
        from app.core.middleware import request_id_var
        req_id = request_id_var.get()
        return req_id if req_id else str(uuid4())
    except Exception:
        return str(uuid4())

def success_response(
    data: Any = None,
    message: str = "Success",
) -> dict:
    return {
        "success": True,
        "message": message,
        "data": data,
        "errors": [],
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "request_id": get_request_id()
    }


def error_response(
    message: str = "An error occurred",
    errors: Optional[list[str]] = None,
) -> dict:
    return {
        "success": False,
        "message": message,
        "data": None,
        "errors": errors or [],
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "request_id": get_request_id()
    }
