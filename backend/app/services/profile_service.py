"""CareerPilot AI -- Profile Service"""

import json
from typing import Any, Optional
from sqlalchemy.orm import Session

from app.models.profile import Profile
from app.repositories.profile_repository import ProfileRepository
from app.repositories.skill_repository import SkillRepository
from app.repositories.project_repository import ProjectRepository
from app.repositories.certification_repository import CertificationRepository
from app.repositories.goal_repository import GoalRepository

from app.engines.career_engine.career_stage import calculate_career_stage
from app.engines.career_engine.career_dna import calculate_career_dna


class ProfileService:
    def __init__(self, db: Session):
        self.profile_repo = ProfileRepository(db)
        self.skill_repo = SkillRepository(db)
        self.project_repo = ProjectRepository(db)
        self.cert_repo = CertificationRepository(db)
        self.goal_repo = GoalRepository(db)

    def get_profile(self, user_id: int) -> Optional[Profile]:
        return self.profile_repo.get_by_user_id(user_id)

    def _recalculate_computed_fields(self, profile: Profile) -> Profile:
        """Re-runs the Career Stage and Career DNA engines and updates completion."""
        # 1. Completion Percentage
        # Sections: Personal, Academic, Professional, Skills, Projects, Certs, Goals
        sections = [
            bool(profile.full_name),
            bool(profile.degree),
            profile.experience_years is not None,
            len(profile.skills) > 0,
            len(profile.projects) > 0,
            len(profile.certifications) > 0,
            profile.career_goal is not None
        ]
        completion_pct = round((sum(sections) / len(sections)) * 100, 1)

        # 2. Career Stage
        dream_role = profile.career_goal.dream_role if profile.career_goal else None
        career_stage = calculate_career_stage(
            experience_years=profile.experience_years,
            graduation_year=profile.graduation_year,
            current_role=profile.current_role,
            dream_role=dream_role,
        )

        # 3. Career DNA
        skills_dict = [{"skill_name": s.skill_name, "category": s.category, "level": s.level} for s in profile.skills]
        projects_dict = [{"difficulty": p.difficulty} for p in profile.projects]
        learning_hours = profile.career_goal.weekly_learning_hours if profile.career_goal else 0.0

        dna = calculate_career_dna(
            skills=skills_dict,
            projects=projects_dict,
            experience_years=profile.experience_years,
            weekly_learning_hours=learning_hours,
        )
        
        dna_json = json.dumps(dna.to_dict())

        return self.profile_repo.update_computed(
            profile=profile,
            completion_pct=completion_pct,
            career_stage=career_stage,
            career_dna_json=dna_json
        )

    def update_section(self, user_id: int, section_data: dict) -> Profile:
        profile = self.get_profile(user_id)
        if not profile:
            raise ValueError("Profile not found")
            
        self.profile_repo.update(profile, **section_data)
        return self._recalculate_computed_fields(profile)

    def replace_skills(self, user_id: int, skills_data: list[dict]) -> Profile:
        profile = self.get_profile(user_id)
        if not profile:
            raise ValueError("Profile not found")
            
        self.skill_repo.create_many(profile.id, skills_data)
        
        # Refresh profile to get new skills
        profile = self.get_profile(user_id)
        return self._recalculate_computed_fields(profile)

    def replace_projects(self, user_id: int, projects_data: list[dict]) -> Profile:
        profile = self.get_profile(user_id)
        if not profile:
            raise ValueError("Profile not found")
            
        self.project_repo.delete_all_by_profile(profile.id)
        for p in projects_data:
            self.project_repo.create(profile.id, **p)
            
        profile = self.get_profile(user_id)
        return self._recalculate_computed_fields(profile)

    def replace_certifications(self, user_id: int, certs_data: list[dict]) -> Profile:
        profile = self.get_profile(user_id)
        if not profile:
            raise ValueError("Profile not found")
            
        self.cert_repo.delete_all_by_profile(profile.id)
        for c in certs_data:
            self.cert_repo.create(profile.id, **c)
            
        profile = self.get_profile(user_id)
        return self._recalculate_computed_fields(profile)

    def upsert_goal(self, user_id: int, goal_data: dict) -> Profile:
        profile = self.get_profile(user_id)
        if not profile:
            raise ValueError("Profile not found")
            
        self.goal_repo.upsert(profile.id, **goal_data)
        
        profile = self.get_profile(user_id)
        return self._recalculate_computed_fields(profile)

    def get_completion_status(self, user_id: int) -> dict:
        profile = self.get_profile(user_id)
        if not profile:
            raise ValueError("Profile not found")
            
        sections = {
            "Personal": bool(profile.full_name),
            "Academic": bool(profile.degree),
            "Professional": profile.experience_years is not None,
            "Skills": len(profile.skills) > 0,
            "Projects": len(profile.projects) > 0,
            "Certifications": len(profile.certifications) > 0,
            "Goals": profile.career_goal is not None,
        }
        
        completed = [k for k, v in sections.items() if v]
        missing = [k for k, v in sections.items() if not v]
        
        return {
            "completion_pct": profile.profile_completion_pct,
            "completed_sections": completed,
            "missing_sections": missing,
        }
