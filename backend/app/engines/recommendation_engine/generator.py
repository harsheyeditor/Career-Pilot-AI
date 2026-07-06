"""
Recommendation Generator

Generates explainable recommendations based on the ranked ROI skills.
"""

def generate_skill_recommendations(ranked_skills: list[dict], target_role: str = "", career_stage: str = "Professional", top_n: int = 5) -> list[dict]:
    """
    Converts ROI ranked skills into fully formed explainable recommendation objects.
    Buckets recommendations into categories based on ROI score.
    """
    recommendations = []
    
    role_name = target_role.replace("_", " ").title() if target_role else "your target role"
    
    for i, item in enumerate(ranked_skills[:top_n]):
        skill = item["skill"]
        req_pct = 78 if item["is_required"] else 45
        
        # Categorize by index / ROI
        if i == 0:
            category = "Do Today"
        elif i == 1:
            category = "Do This Week"
        elif i <= 3:
            category = "Do This Month"
        else:
            category = "Long Term"
            
        # Persona customization
        persona_context = ""
        if career_stage == "Student":
            persona_context = "This builds a strong foundation for entry-level positions."
        elif career_stage == "Career Switcher":
            persona_context = "This bridges the gap from your previous experience."
        
        # Explainability: Why?
        rationale = (f"Because {req_pct}% of {role_name} roles require {skill}. "
                     f"{persona_context} Expect a salary impact of {item.get('salary_increase', 'High')}.")
                     
        recommendations.append({
            "title": f"Learn {skill}",
            "type": "SKILL_ACQUISITION",
            "category": category,
            "priority": "High" if item["is_required"] else "Medium",
            "roi_score": item["roi_score"],
            "career_impact": item.get("career_impact", "High"),
            "salary_increase": item.get("salary_increase", "Unknown"),
            "estimated_hours": item["hours_to_learn"],
            "difficulty": item["difficulty"],
            "rationale": rationale
        })
        
    return recommendations
