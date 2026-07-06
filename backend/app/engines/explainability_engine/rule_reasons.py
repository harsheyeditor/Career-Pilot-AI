"""
Rule Reasons Generator

Generates text explaining rule-based scores (Readiness, Skill Gaps).
"""

def explain_readiness(score: float, level: str, strengths: list, weaknesses: list) -> str:
    """
    Generates a human-readable summary of the candidate's readiness.
    """
    explanation = f"Your career readiness score is {score}/100, placing you at the '{level}' level. "
    
    if strengths:
        explanation += f"You have strong alignment in {', '.join(strengths[:3])}. "
        
    if weaknesses:
        explanation += f"However, your profile shows significant gaps in {', '.join(weaknesses[:3])}, which are heavily weighted for this role."
        
    return explanation.strip()

def explain_next_actions(missing_required: list) -> str:
    """
    Suggests immediate next actions based on missing skills.
    """
    if missing_required:
        return f"Your immediate next action should be acquiring required skills such as {', '.join(missing_required[:2])}."
    return "You have all required skills! Focus on preferred skills or advanced projects to stand out."
