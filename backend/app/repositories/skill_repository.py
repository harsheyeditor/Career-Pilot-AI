"""CareerPilot AI -- Skill Repository"""

from sqlalchemy.orm import Session
from app.models.user_skill import UserSkill


class SkillRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_profile(self, profile_id: int) -> list[UserSkill]:
        return self.db.query(UserSkill).filter(UserSkill.profile_id == profile_id).all()

    def delete_by_profile(self, profile_id: int) -> None:
        self.db.query(UserSkill).filter(UserSkill.profile_id == profile_id).delete()
        self.db.commit()

    def create_many(self, profile_id: int, skills: list[dict]) -> list[UserSkill]:
        """Replace all skills for a profile (delete + insert)."""
        self.delete_by_profile(profile_id)
        new_skills = [
            UserSkill(
                profile_id=profile_id,
                skill_name=s["skill_name"],
                category=s["category"],
                level=s["level"],
            )
            for s in skills
        ]
        self.db.add_all(new_skills)
        self.db.commit()
        return new_skills
