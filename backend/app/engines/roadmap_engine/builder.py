"""
Roadmap Engine Builder

Builds a dependency-aware learning roadmap.
"""
import os
import json
from functools import lru_cache
from typing import List, Dict, Any

SKILLS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))), 'knowledge_base', 'skills')

@lru_cache(maxsize=32)
def load_skill_metadata() -> dict:
    filepath = os.path.join(SKILLS_DIR, 'metadata.json')
    if not os.path.exists(filepath):
        return {}
    with open(filepath, 'r') as f:
        return json.load(f)

from app.engines.roadmap_engine.graph import SkillGraph

def build_roadmap(target_skills: list[str], weekly_hours: int = 10, consistency: str = "Medium") -> dict:
    """
    Schedules a list of skills into weeks based on hours and graph dependencies.
    """
    metadata = load_skill_metadata()
    
    # Adjust capacity based on consistency (Learning Momentum)
    if consistency == "High":
        weekly_hours = int(weekly_hours * 1.2)
    elif consistency == "Low":
        weekly_hours = int(weekly_hours * 0.8)
    
    # Build the Dependency Graph
    graph = SkillGraph()
    for s in target_skills:
        graph.add_node(s)
        reqs = metadata.get(s, {}).get("prerequisites", [])
        for req in reqs:
            if req in target_skills: # Only add edge if prereq is in targets
                graph.add_edge(req, s)
                
    # Traverse graph in Topological Order
    ordered_skills = graph.topological_sort()
    
    scheduled_weeks = []
    current_week = 1
    current_week_hours = 0
    current_week_skills = []
    
    for skill in ordered_skills:
        hours_needed = metadata.get(skill, {}).get("hours_to_learn", 40)
        
        if current_week_hours + hours_needed > weekly_hours and current_week_skills:
            scheduled_weeks.append({
                "week": current_week,
                "skills": current_week_skills,
                "total_hours": current_week_hours
            })
            current_week += 1
            current_week_skills = []
            current_week_hours = 0
            
        current_week_skills.append(skill)
        current_week_hours += hours_needed
        
    if current_week_skills:
        scheduled_weeks.append({
            "week": current_week,
            "skills": current_week_skills,
            "total_hours": current_week_hours
        })
        
    return {
        "weekly_capacity": weekly_hours,
        "total_weeks": current_week,
        "roadmap": scheduled_weeks
    }
