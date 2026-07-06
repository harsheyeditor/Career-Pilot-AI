"""
Feature Encoder

Responsible for encoding categorical variables, normalizing numerical
features, and converting raw feature sets into model-ready structures.
"""
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

NUMERIC_FEATURES = [
    'experience_years', 'dna_programming', 'dna_data', 
    'dna_machine_learning', 'dna_deep_learning', 'dna_cloud', 
    'dna_devops', 'dna_projects', 'dna_experience'
]
CATEGORICAL_FEATURES = ['education_level']

def encode_features_fit_transform(df: pd.DataFrame):
    """
    Fits and transforms the dataset. Used during training.
    """
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), NUMERIC_FEATURES),
            ('cat', OneHotEncoder(handle_unknown='ignore', sparse_output=False), CATEGORICAL_FEATURES)
        ]
    )
    
    encoded_array = preprocessor.fit_transform(df)
    
    # Get feature names after transformation
    num_names = NUMERIC_FEATURES
    cat_names = preprocessor.named_transformers_['cat'].get_feature_names_out(CATEGORICAL_FEATURES).tolist()
    feature_names = num_names + cat_names
    
    # Store feature names in the preprocessor object for explainability
    preprocessor.feature_names_ = feature_names
    
    return encoded_array, preprocessor

def encode_features_transform(df: pd.DataFrame, encoder: ColumnTransformer):
    """
    Transforms the dataset using a pre-fitted encoder. Used during inference.
    """
    return encoder.transform(df)
