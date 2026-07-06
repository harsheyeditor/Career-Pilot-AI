"""
Feature Pipeline

Orchestrates the entire feature store process (Build -> Validate -> Encode).
"""
import pandas as pd
from .feature_builder import build_inference_features
from .feature_validator import validate_features
from .feature_encoder import encode_features_transform

def process_inference_pipeline(profile_dict: dict, career_dna: dict, encoder):
    """
    End-to-end pipeline for converting a raw user profile into 
    an ML-ready encoded feature array.
    """
    # 1. Build raw features
    df = build_inference_features(profile_dict, career_dna)
    
    # 2. Validate
    validate_features(df)
    
    # 3. Encode
    encoded_array = encode_features_transform(df, encoder)
    
    return encoded_array, df
