"""
CareerPilot AI — Database Base
Defines the declarative base for all SQLAlchemy ORM models.
"""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """
    Base class for all SQLAlchemy ORM models.

    All models must inherit from this class.
    Never access the database directly — always use repositories.
    """

    pass
