"""
CareerPilot AI — Application Configuration
Reads settings from environment variables via pydantic-settings.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
        protected_namespaces=("settings_",),
    )

    # Application
    app_name: str = "CareerPilot AI"
    app_version: str = "0.1.0"
    debug: bool = False
    env: str = "development"

    # Database
    database_url: str = "sqlite:///./careerpilot.db"

    # Security
    secret_key: str = "change-this-in-production"
    jwt_secret: str = "change-this-in-production"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    # CORS
    allowed_origins: str = "http://localhost:5173,http://localhost:3000"

    # Logging
    log_level: str = "DEBUG"
    log_dir: str = "../logs"

    # ML Models
    model_directory: str = "../models/trained"

    @property
    def origins_list(self) -> list[str]:
        """Return CORS origins as a list."""
        return [origin.strip() for origin in self.allowed_origins.split(",")]


settings = Settings()
