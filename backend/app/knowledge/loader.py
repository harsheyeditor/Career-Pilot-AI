"""
CareerPilot AI -- Knowledge Base Loader
Loads JSON files from the knowledge_base directory into memory.
"""

import json
import os
from pathlib import Path
from typing import Any, Dict, List


class KnowledgeLoader:
    def __init__(self, base_dir: str = "knowledge_base"):
        # The base_dir is relative to the backend root if running from backend
        # Let's resolve it absolutely based on this file's location
        current_dir = Path(__file__).resolve().parent
        backend_dir = current_dir.parent.parent
        project_root = backend_dir.parent
        self.base_path = project_root / base_dir

    def _load_json(self, path: Path) -> Any:
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading {path}: {e}")
            return None

    def load_roles(self) -> List[Dict[str, Any]]:
        roles_dir = self.base_path / "roles"
        roles = []
        if roles_dir.exists() and roles_dir.is_dir():
            for file in roles_dir.glob("*.json"):
                data = self._load_json(file)
                if data:
                    roles.append(data)
        return roles

    def load_skills(self) -> Dict[str, Any]:
        skills_file = self.base_path / "skills" / "skills.json"
        if skills_file.exists():
            return self._load_json(skills_file)
        return {"categories": []}

    def load_metadata(self) -> Dict[str, Any]:
        meta_file = self.base_path / "metadata" / "version.json"
        if meta_file.exists():
            return self._load_json(meta_file)
        return {}


# Global instance for easy import
knowledge_loader = KnowledgeLoader()
