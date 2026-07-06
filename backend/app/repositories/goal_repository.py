"""CareerPilot AI -- Goal Repository"""

from typing import Optional
from sqlalchemy.orm import Session
from app.models.career_goal import CareerGoal


class GoalRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_profile(self, profile_id: int) -> Optional[CareerGoal]:
        return self.db.query(CareerGoal).filter(CareerGoal.profile_id == profile_id).first()

    def upsert(self, profile_id: int, **kwargs) -> CareerGoal:
        """Create or update the career goal for a profile."""
        goal = self.get_by_profile(profile_id)
        if goal is None:
            goal = CareerGoal(profile_id=profile_id, **kwargs)
            self.db.add(goal)
        else:
            for key, value in kwargs.items():
                if value is not None:
                    setattr(goal, key, value)
        self.db.commit()
        self.db.refresh(goal)
        return goal
