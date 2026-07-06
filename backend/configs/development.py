"""
CareerPilot AI — Development Configuration
Inherits base settings and overrides for local development.
"""

from app.core.config import Settings


class DevelopmentSettings(Settings):
    """Development-specific settings."""

    env: str = "development"
    debug: bool = True
    log_level: str = "DEBUG"
    database_url: str = "sqlite:///./careerpilot_dev.db"


settings = DevelopmentSettings()
