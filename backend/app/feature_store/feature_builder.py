"""
Feature Builder

Responsible for extracting raw data (e.g., from a Career Profile or DNA)
and building the raw feature sets needed for ML predictions.
"""
import pandas as pd

def build_inference_features(profile_dict: dict, career_dna: dict) -> pd.DataFrame:
    """
    Combines Career Profile and DNA context into a unified DataFrame row
    that matches the training data schema.
    """
    row = {
        'experience_years': profile_dict.get('experience_years', 0),
        'education_level': profile_dict.get('degree', 'Bachelors'), # Fallback
        'dna_programming': career_dna.get('programming', 0),
        'dna_data': career_dna.get('data', 0),
        'dna_machine_learning': career_dna.get('machine_learning', 0),
        'dna_deep_learning': career_dna.get('deep_learning', 0),
        'dna_cloud': career_dna.get('cloud', 0),
        'dna_devops': career_dna.get('devops', 0),
        'dna_projects': career_dna.get('projects', 0),
        'dna_experience': career_dna.get('experience', 0)
    }
    
    # Map degrees to our dataset categories
    edu = row['education_level'].lower() if row['education_level'] else 'bachelors'
    if 'master' in edu or 'm.s' in edu or 'm.tech' in edu:
        row['education_level'] = 'Masters'
    elif 'phd' in edu or 'doctor' in edu:
        row['education_level'] = 'PhD'
    elif 'self' in edu or 'bootcamp' in edu:
        row['education_level'] = 'Self-Taught'
    else:
        row['education_level'] = 'Bachelors'
        
    return pd.DataFrame([row])
