"""
CareerPilot AI — CareerGoal ORM Model
Stores the user's career aspirations and learning commitment.
"""

from datetime import datetime
from typing import Optional

from sqlalchemy import DateTime, Float, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class CareerGoal(Base):
    """
    The user's career goal.

    One goal per user. All future AI recommendations are
    oriented toward achieving this goal.

    Fields:
    - dream_role: Target job title
    - dream_company: Target employer (optional)
    - target_salary_lpa: Financial aspiration
    - timeline_months: How long they want to reach the goal
    - weekly_learning_hours: Self-reported learning commitment
    """

    __tablename__ = "career_goals"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    profile_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("profiles.id", ondelete="CASCADE"), unique=True, nullable=False
    )
    dream_role: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    dream_company: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    target_salary_lpa: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    timeline_months: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    weekly_learning_hours: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    # Relationships
    profile: Mapped["Profile"] = relationship("Profile", back_populates="career_goal")  # noqa: F821

    def __repr__(self) -> str:
        return f"<CareerGoal profile_id={self.profile_id} dream={self.dream_role}>"
