"""
CareerPilot AI — Testing Configuration
Uses an in-memory SQLite database for fast, isolated tests.
"""

from app.core.config import Settings


class TestingSettings(Settings):
    """Testing-specific settings."""

    env: str = "testing"
    debug: bool = False
    log_level: str = "ERROR"
    database_url: str = "sqlite:///:memory:"
    allowed_origins: str = "http://testserver"
