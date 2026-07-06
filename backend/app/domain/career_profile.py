from pydantic import BaseModel
from typing import List, Optional, Dict, Any

class CareerProfile(BaseModel):
    profile_id: int
    full_name: str
    career_stage: str
    career_goal: Optional[str] = None
    skills: List[str] = []
    career_dna: Dict[str, Any] = {}
    
    class Config:
        from_attributes = True
