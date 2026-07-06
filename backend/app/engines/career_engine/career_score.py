"""
Career Readiness Score Engine

Evaluates how ready a candidate is for their dream role,
calculating skill gaps, experience gaps, and timeline feasibility.
"""
import os
import json
from pathlib import Path
from typing import Dict, Any, List
from functools import lru_cache

ROLE_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))), 'knowledge_base', 'roles')

@lru_cache(maxsize=32)
def load_role_kb(role_id: str) -> dict:
    """Loads the target role JSON from the knowledge base."""
    # Convert 'Data Scientist' to 'data_scientist'
    filename = role_id.lower().replace(' ', '_') + '.json'
    filepath = os.path.join(ROLE_DIR, filename)
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Role file not found: {filename}")
    with open(filepath, 'r') as f:
        return json.load(f)

def calculate_readiness_score(career_dna: dict, role_id: str) -> dict:
    """
    Computes a readiness score out of 100 based on the overlap
    between a user's Career DNA and the target role's dynamic DNA weights.
    """
    role_data = load_role_kb(role_id)
    dna_weights = role_data.get('dna_weights', {})
    
    if not dna_weights:
        # Fallback equal weights if missing
        dna_weights = {k: (100 / len(career_dna)) for k in career_dna.keys()}
        
    score = 0.0
    strengths = []
    weaknesses = []
    
    # Calculate weighted score based on user DNA vs Role Weights
    for dimension, weight in dna_weights.items():
        # User's score for this dimension (0-100)
        # e.g., 'programming' -> user has 80. Weight is 20%. -> Adds 16 to final score.
        user_val = career_dna.get(dimension, 0)
        dimension_score = user_val * (weight / 100.0)
        score += dimension_score
        
        # Categorize strengths/weaknesses
        if weight >= 10: # Only care about important dimensions for strengths
            if user_val >= 70:
                strengths.append(dimension)
            elif user_val < 40:
                weaknesses.append(dimension)
                
    final_score = round(min(100.0, score), 1)
    
    # Define readiness level
    if final_score >= 80:
        level = "Highly Ready"
    elif final_score >= 50:
        level = "Intermediate / Close to Match"
    else:
        level = "Beginner / Foundational Stage"

    return {
        "readiness_score": final_score,
        "readiness_level": level,
        "strengths": strengths,
        "weaknesses": weaknesses,
        "role_title": role_data.get("title", role_id)
    }
