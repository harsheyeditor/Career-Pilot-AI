"""
Goal Feasibility Engine

Calculates current state vs target state gap, estimated timeline, and probability.
"""

def calculate_feasibility(current_role: str, target_role: str, current_readiness: float) -> dict:
    """
    Computes feasibility metrics for transitioning to a target role.
    """
    if not current_role:
        current_role = "Entry Level / Student"
        
    # Heuristics based on readiness score
    # Lower readiness = longer time, lower probability
    
    # Base probability is just the readiness score, but scaled and capped
    probability = min(99.0, max(5.0, current_readiness))
    
    # Timeline estimation: 
    # If 100% ready -> 1 month
    # If 0% ready -> 24 months
    missing_pct = 100.0 - current_readiness
    estimated_months = int(max(1, (missing_pct / 100.0) * 24))
    
    return {
        "current_role": current_role,
        "target_role": target_role.replace("_", " ").title(),
        "feasibility_probability": round(probability, 1),
        "estimated_timeline_months": estimated_months,
        "gap_percentage": round(missing_pct, 1)
    }
