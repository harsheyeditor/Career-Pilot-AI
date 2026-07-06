"""
CareerPilot AI — UserSkill ORM Model
Stores a user's skills with category and proficiency level.
"""

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class UserSkill(Base):
    """
    Represents a single skill in the user's profile.

    Skills are always stored with a category and proficiency level.
    Never store raw skill strings without taxonomy context.
    """

    __tablename__ = "user_skills"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    profile_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("profiles.id", ondelete="CASCADE"), nullable=False, index=True
    )
    skill_name: Mapped[str] = mapped_column(String(100), nullable=False)
    category: Mapped[str] = mapped_column(String(50), nullable=False)  # e.g. PROGRAMMING
    level: Mapped[str] = mapped_column(String(20), nullable=False)     # Beginner/Intermediate/Advanced/Expert
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    # Relationships
    profile: Mapped["Profile"] = relationship("Profile", back_populates="skills")  # noqa: F821

    def __repr__(self) -> str:
        return f"<UserSkill {self.skill_name} [{self.category}] {self.level}>"
