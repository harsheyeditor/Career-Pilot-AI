from pydantic import BaseModel
from typing import List, Optional

class SkillRecommendation(BaseModel):
    skill_name: str
    priority: str
    roi_score: float
    reason: str
    estimated_hours: int

class RecommendationSet(BaseModel):
    target_role: str
    recommendations: List[SkillRecommendation]
