"""
CareerPilot AI — Profile ORM Model (Sprint 1 — Expanded)
Full career profile: personal, academic, professional, and computed fields.
"""

from datetime import datetime
from typing import Optional

from sqlalchemy import DateTime, Float, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class Profile(Base):
    """
    Complete career profile model.

    Stores user's full career state across 4 sections:
    personal, academic, professional, and computed (DNA, completion).

    Business analysis happens in engines, not here.
    """

    __tablename__ = "profiles"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False
    )

    # ─── Personal ─────────────────────────────────────────────
    full_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    country: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    state: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    career_stage: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)

    # ─── Academic ─────────────────────────────────────────────
    degree: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    branch: Mapped[Optional[str]] = mapped_column(String(150), nullable=True)
    college: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    graduation_year: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    cgpa: Mapped[Optional[float]] = mapped_column(Float, nullable=True)

    # ─── Professional ─────────────────────────────────────────
    current_role: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    experience_years: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    current_salary_lpa: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    preferred_location: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)

    # ─── Computed (updated by engines) ────────────────────────
    profile_completion_pct: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    career_dna_json: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    # ─── Timestamps ───────────────────────────────────────────
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

    # ─── Relationships ────────────────────────────────────────
    user: Mapped["User"] = relationship("User", back_populates="profile")  # noqa: F821
    skills: Mapped[list["UserSkill"]] = relationship(  # noqa: F821
        "UserSkill", back_populates="profile", cascade="all, delete-orphan"
    )
    projects: Mapped[list["Project"]] = relationship(  # noqa: F821
        "Project", back_populates="profile", cascade="all, delete-orphan"
    )
    certifications: Mapped[list["Certification"]] = relationship(  # noqa: F821
        "Certification", back_populates="profile", cascade="all, delete-orphan"
    )
    career_goal: Mapped[Optional["CareerGoal"]] = relationship(  # noqa: F821
        "CareerGoal", back_populates="profile", uselist=False, cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<Profile id={self.id} user_id={self.user_id} stage={self.career_stage}>"
