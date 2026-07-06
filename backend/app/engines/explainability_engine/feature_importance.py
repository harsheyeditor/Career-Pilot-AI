"""
Feature Importance Engine

Extracts and interprets which features contributed most heavily
to a specific machine learning prediction.
"""
import numpy as np

def extract_importance_rf(model, feature_names: list) -> dict:
    """
    Returns a dictionary mapping feature names to their relative importance
    using a Random Forest model's feature_importances_.
    """
    if not hasattr(model, "feature_importances_"):
        return {}
        
    importances = model.feature_importances_
    
    # Sort by importance
    importance_map = {name: float(weight) for name, weight in zip(feature_names, importances)}
    sorted_map = dict(sorted(importance_map.items(), key=lambda item: item[1], reverse=True))
    
    return sorted_map
