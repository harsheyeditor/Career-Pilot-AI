"""
CareerPilot AI — Certification ORM Model
Stores professional certifications on the user's profile.
"""

from datetime import datetime
from typing import Optional

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class Certification(Base):
    """
    Represents a professional certification.

    Certifications demonstrate verified knowledge.
    Used by Career DNA engine as a signal of credentialed skills.
    """

    __tablename__ = "certifications"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    profile_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("profiles.id", ondelete="CASCADE"), nullable=False, index=True
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    provider: Mapped[str] = mapped_column(String(255), nullable=False)
    issue_date: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)   # YYYY-MM
    credential_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    # Relationships
    profile: Mapped["Profile"] = relationship("Profile", back_populates="certifications")  # noqa: F821

    def __repr__(self) -> str:
        return f"<Certification '{self.name}' from {self.provider}>"
