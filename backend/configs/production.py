"""
CareerPilot AI — Production Configuration
Inherits base settings and overrides for production.
All secrets must be provided via environment variables — never hardcoded.
"""

from app.core.config import Settings


class ProductionSettings(Settings):
    """Production-specific settings."""

    env: str = "production"
    debug: bool = False
    log_level: str = "WARNING"
    # DATABASE_URL must be set as an environment variable pointing to PostgreSQL
