"""
Skill Gap Engine

Compares the user's current profile against the target role's
required and preferred skills to identify actionable gaps.
"""
import os
import json
from functools import lru_cache
from typing import List, Dict, Any

ROLE_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))), 'knowledge_base', 'roles')

@lru_cache(maxsize=32)
def load_role_kb(role_id: str) -> dict:
    filename = role_id.lower().replace(' ', '_') + '.json'
    filepath = os.path.join(ROLE_DIR, filename)
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Role file not found: {filename}")
    with open(filepath, 'r') as f:
        return json.load(f)

def analyze_skill_gap(current_skills: list[str], target_role_id: str) -> dict:
    """
    Categorizes skills into possessed, missing_required, and missing_preferred.
    """
    role_data = load_role_kb(target_role_id)
    
    req_skills = set([s.lower() for s in role_data.get("required_skills", [])])
    pref_skills = set([s.lower() for s in role_data.get("preferred_skills", [])])
    current_lower = set([s.lower() for s in current_skills])
    
    possessed = current_lower.intersection(req_skills.union(pref_skills))
    missing_req = req_skills - current_lower
    missing_pref = pref_skills - current_lower
    
    # Capitalize them back (simplified approach)
    def cap(skill_list):
        return [s.title() if s != "sql" and s != "aws" and s != "gcp" else s.upper() for s in skill_list]

    return {
        "possessed_skills": cap(list(possessed)),
        "missing_required": cap(list(missing_req)),
        "missing_preferred": cap(list(missing_pref)),
        "gap_score_percentage": round((len(missing_req) / max(1, len(req_skills))) * 100.0, 1)
    }
