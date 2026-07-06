"""
Feature Validator

Responsible for ensuring that generated features meet the expected
schema, types, and constraints required by the ML models.
"""
import pandas as pd

def validate_features(df: pd.DataFrame) -> bool:
    """
    Validates the structure and absence of NaNs.
    """
    if df.empty:
        raise ValueError("Feature DataFrame is empty.")
        
    expected_cols = [
        'experience_years', 'education_level', 'dna_programming', 'dna_data', 
        'dna_machine_learning', 'dna_deep_learning', 'dna_cloud', 'dna_devops', 
        'dna_projects', 'dna_experience'
    ]
    
    for col in expected_cols:
        if col not in df.columns:
            raise ValueError(f"Missing required feature column: {col}")
            
    if df.isnull().values.any():
        raise ValueError("Features contain missing values (NaNs).")
        
    return True
