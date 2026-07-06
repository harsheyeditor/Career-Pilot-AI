from pydantic import BaseModel
from typing import List, Dict

class WeekPlan(BaseModel):
    week_number: int
    focus_skill: str
    hours_required: int
    activities: List[str]

class Roadmap(BaseModel):
    target_role: str
    total_weeks: int
    weekly_plan: List[WeekPlan]
