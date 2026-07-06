"""
Model Registry

Centralized registry to load, cache, and serve machine learning models.
Prevents manual pickle loading across the application.
"""
import os
import joblib
from typing import Any, Dict

MODELS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__)))), 'models')

class ModelRegistry:
    def __init__(self):
        self._models: Dict[str, Any] = {}

    def load_model(self, name: str, filename: str):
        """Loads a model from path into the registry."""
        path = os.path.join(MODELS_DIR, filename)
        if not os.path.exists(path):
            print(f"Warning: Model file not found at {path}")
            return
            
        self._models[name] = joblib.load(path)
        print(f"Loaded model '{name}' from {filename}")

    def get(self, name: str) -> Any:
        """Retrieves a model by name."""
        if name not in self._models:
            raise ValueError(f"Model '{name}' not found in registry.")
        return self._models[name]

# Global registry instance
registry = ModelRegistry()

def initialize_registry():
    """Loads all active models at startup."""
    registry.load_model("salary_model", "trained/salary_model.joblib")
    registry.load_model("job_match_model", "trained/job_match_model.joblib")
    registry.load_model("job_classes", "trained/job_classes.joblib")
    registry.load_model("feature_encoder", "trained/feature_encoder.joblib")
