"""
CareerPilot AI — Logging Configuration
Structured logging for API, prediction, and system events.
"""

import logging
import sys
from pathlib import Path

from app.core.config import settings


def setup_logging() -> logging.Logger:
    """
    Configure application-wide logging.

    Returns:
        Logger: Configured root logger.
    """
    log_level = getattr(logging, settings.log_level.upper(), logging.INFO)

    # Ensure log directories exist
    log_dir = Path(settings.log_dir)
    for subdir in ["api", "system", "prediction"]:
        (log_dir / subdir).mkdir(parents=True, exist_ok=True)

    # Root logger configuration
    logging.basicConfig(
        level=log_level,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[
            logging.StreamHandler(sys.stdout),
        ],
    )

    logger = logging.getLogger("careerpilot")
    logger.setLevel(log_level)

    return logger


logger = setup_logging()
