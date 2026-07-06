"""
Dataset Registry

Tracks datasets and their metadata (versions, descriptions, target columns)
so the system has a single source of truth for training sets.
"""

import os
import pandas as pd

# Path to the root of the repo (Career Pilot AI)
DATASETS_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

class DatasetRegistry:
    def __init__(self):
        self.datasets = {
            "synthetic_profiles_v1": {
                "path": os.path.join(DATASETS_DIR, "datasets", "raw", "synthetic_profiles.csv"),
                "description": "Synthetic profile data generated for Sprint 2 models",
                "regression_target": "salary_lpa",
                "classification_target": "best_role"
            }
        }

    def get_dataset_path(self, name: str) -> str:
        if name not in self.datasets:
            raise ValueError(f"Dataset {name} not found in registry.")
        return self.datasets[name]["path"]

    def load_dataset(self, name: str) -> pd.DataFrame:
        path = self.get_dataset_path(name)
        if not os.path.exists(path):
            raise FileNotFoundError(f"Dataset file missing at {path}")
        return pd.read_csv(path)

registry = DatasetRegistry()
