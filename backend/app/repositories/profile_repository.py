"""CareerPilot AI -- Profile Repository
All database operations for the Profile model.
"""

from typing import Optional, Any
from sqlalchemy.orm import Session, joinedload
from app.models.profile import Profile


class ProfileRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_user_id(self, user_id: int) -> Optional[Profile]:
        return (
            self.db.query(Profile)
            .options(
                joinedload(Profile.skills),
                joinedload(Profile.projects),
                joinedload(Profile.certifications),
                joinedload(Profile.career_goal),
            )
            .filter(Profile.user_id == user_id)
            .first()
        )

    def create(self, user_id: int) -> Profile:
        profile = Profile(user_id=user_id)
        self.db.add(profile)
        self.db.commit()
        self.db.refresh(profile)
        return profile

    def update(self, profile: Profile, **kwargs: Any) -> Profile:
        for key, value in kwargs.items():
            if hasattr(profile, key) and value is not None:
                setattr(profile, key, value)
        self.db.commit()
        self.db.refresh(profile)
        return profile

    def update_computed(self, profile: Profile, completion_pct: float, career_stage: str, career_dna_json: str) -> Profile:
        profile.profile_completion_pct = completion_pct
        profile.career_stage = career_stage
        profile.career_dna_json = career_dna_json
        self.db.commit()
        self.db.refresh(profile)
        return profile
