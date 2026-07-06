from pydantic import BaseModel
from typing import Dict

class CareerDNA(BaseModel):
    programming: float = 0.0
    machine_learning: float = 0.0
    cloud_devops: float = 0.0
    data_engineering: float = 0.0
    tools: float = 0.0
    soft_skills: float = 0.0
    projects: float = 0.0
    experience: float = 0.0

    @classmethod
    def from_dict(cls, data: Dict[str, float]) -> "CareerDNA":
        return cls(**data)
