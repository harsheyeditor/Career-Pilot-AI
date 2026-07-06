"""
Reason Generator

Generates human-readable explanations and actionable recommendations
based on feature importance and the career graph.
"""

def generate_reasons(importance_map: dict, top_n: int = 3) -> dict:
    """
    Translates mathematical feature importance into plain English sentences,
    and returns a structured list of top features.
    """
    reasons = []
    top_features = []
    
    count = 0
    for feature, weight in importance_map.items():
        if count >= top_n:
            break
            
        clean_feature = feature.replace("dna_", "").replace("_", " ").title()
        top_features.append(clean_feature)
        
        if weight > 0.15:
            reasons.append(f"Your strong alignment in {clean_feature} was a major factor in this prediction ({(weight*100):.1f}% impact).")
        elif weight > 0.05:
            reasons.append(f"Your {clean_feature} profile contributed moderately to this result.")
            
        count += 1
        
    if not reasons:
        reasons.append("Your overall profile provides a balanced match without any single overwhelming factor.")
        
    return {
        "text_reasons": reasons,
        "top_features": top_features
    }
