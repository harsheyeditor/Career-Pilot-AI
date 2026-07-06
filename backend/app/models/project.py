"""
CareerPilot AI — Project ORM Model
Stores portfolio projects on the user's profile.
"""

from datetime import datetime
from typing import Optional

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class Project(Base):
    """
    Represents a portfolio project.

    Projects are used by the Career DNA engine to compute the
    PROJECTS dimension score. Difficulty affects weight.
    """

    __tablename__ = "projects"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    profile_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("profiles.id", ondelete="CASCADE"), nullable=False, index=True
    )
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    category: Mapped[str] = mapped_column(String(100), nullable=False)     # e.g. Machine Learning
    difficulty: Mapped[str] = mapped_column(String(20), nullable=False)    # Beginner/Intermediate/Advanced
    duration_months: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    github_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    # Relationships
    profile: Mapped["Profile"] = relationship("Profile", back_populates="projects")  # noqa: F821

    def __repr__(self) -> str:
        return f"<Project '{self.title}' [{self.difficulty}]>"
