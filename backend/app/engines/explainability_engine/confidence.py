"""
Confidence Scoring

Calculates a confidence interval or probability score for a given
prediction, providing transparency into the model's certainty.
"""
import numpy as np

def calculate_confidence(prediction_probabilities: np.ndarray) -> float:
    """
    Given an array of class probabilities, calculates a normalized confidence score (0 to 100).
    """
    if len(prediction_probabilities) == 0:
        return 0.0
    return round(float(np.max(prediction_probabilities)) * 100.0, 1)

def calculate_salary_confidence(dna_dict: dict) -> float:
    """
    Derives confidence for Salary Prediction using input completeness and distance from mean experience.
    A simple heuristic: If profile has balanced DNA scores and reasonable experience, confidence is higher.
    """
    # 1. Check completeness (how many non-zero DNA values)
    dna_values = list(dna_dict.values())
    if not dna_values:
        return 50.0
        
    completeness = sum(1 for v in dna_values if v > 0) / len(dna_values)
    
    # 2. Add some deterministic variation based on the DNA average
    # Higher average DNA means we are predicting in a more common range vs edge cases
    avg_dna = sum(dna_values) / len(dna_values)
    variation_penalty = abs(50 - avg_dna) * 0.2  # Penalty for extreme profiles
    
    base_confidence = 85.0
    confidence = base_confidence * completeness - variation_penalty
    
    # Bound between 60% and 98%
    return round(max(60.0, min(98.0, float(confidence))), 1)

def get_top_matches(probabilities: np.ndarray, classes: list, top_k: int = 3) -> list[dict]:
    """
    Returns the top K classes and their confidence percentages.
    """
    if probabilities.ndim > 1:
        probabilities = probabilities[0] # Take first row if 2D
        
    # Get indices of top k probabilities
    top_indices = np.argsort(probabilities)[::-1][:top_k]
    
    results = []
    for idx in top_indices:
        results.append({
            "role": classes[idx],
            "confidence": round(float(probabilities[idx]) * 100.0, 1)
        })
        
    return results
