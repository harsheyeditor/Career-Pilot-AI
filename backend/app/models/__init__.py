"""
CareerPilot AI -- Models Package
Import all ORM models here so SQLAlchemy can discover them via Base.metadata.
"""

from app.models.user import User
from app.models.profile import Profile
from app.models.user_skill import UserSkill
from app.models.project import Project
from app.models.certification import Certification
from app.models.career_goal import CareerGoal

__all__ = ["User", "Profile", "UserSkill", "Project", "Certification", "CareerGoal"]
