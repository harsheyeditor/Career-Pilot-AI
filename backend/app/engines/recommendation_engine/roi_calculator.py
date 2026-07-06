"""
Career ROI Calculator Engine

Ranks missing skills using a composite ROI score balancing
impact against time and difficulty.
"""
import os
import json
from functools import lru_cache
from typing import List, Dict, Any

SKILLS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))), 'knowledge_base', 'skills')
METADATA_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))), 'knowledge_base', 'skills', 'metadata.json')

@lru_cache(maxsize=32)
def load_skill_metadata() -> dict:
    filepath = os.path.join(SKILLS_DIR, 'metadata.json')
    if not os.path.exists(filepath):
        return {}
    with open(filepath, 'r') as f:
        return json.load(f)

def calculate_skill_roi(skill_name: str, is_required: bool, target_role: str = "") -> dict:
    """
    Calculates Priority (ROI) based on:
    ROI = (Career Impact * Job Demand * Goal Alignment * Learning Efficiency) / Difficulty
    """
    metadata = load_skill_metadata().get(skill_name, {})
    
    # Defaults if missing from metadata
    hours = metadata.get('hours_to_learn', 40)
    difficulty = metadata.get('difficulty', 'Intermediate')
    
    # 1. Career Impact (1-10)
    career_impact = 9.0 if is_required else 6.0
    
    # 2. Job Demand (1-10, mocked from metadata or defaults)
    job_demand = 8.5
    
    # 3. Goal Alignment (1-10)
    goal_alignment = 9.5 if is_required else 7.0
    
    # 4. Learning Efficiency (1-10) based on hours
    # Faster to learn = higher efficiency
    learning_efficiency = max(1.0, 10.0 - (hours / 20.0))
    
    # 5. Difficulty (1-10)
    diff_map = {"Beginner": 3.0, "Intermediate": 6.0, "Advanced": 9.0}
    diff_val = diff_map.get(difficulty, 6.0)
    
    # Formula Calculation
    raw_roi = (career_impact * job_demand * goal_alignment * learning_efficiency) / diff_val
    
    # Normalize to 0-100 scale
    normalized_roi = min(100.0, max(0.0, raw_roi * 1.5))
    
    salary_increase = "₹1.5L" if is_required else "₹0.8L"
    
    return {
        "skill": skill_name,
        "roi_score": int(normalized_roi),
        "career_impact": "High" if career_impact >= 8 else "Medium",
        "salary_increase": salary_increase,
        "hours_to_learn": hours,
        "difficulty": difficulty,
        "is_required": is_required
    }

def rank_skills_by_roi(missing_required: list[str], missing_preferred: list[str], target_role: str = "") -> list[dict]:
    """
    Takes missing skills, computes ROI for each, and sorts them descending.
    """
    ranked = []
    for skill in missing_required:
        ranked.append(calculate_skill_roi(skill, is_required=True, target_role=target_role))
    for skill in missing_preferred:
        ranked.append(calculate_skill_roi(skill, is_required=False, target_role=target_role))
        
    ranked.sort(key=lambda x: x['roi_score'], reverse=True)
    return ranked
