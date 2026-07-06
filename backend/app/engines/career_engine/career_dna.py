"""
CareerPilot AI -- Career DNA Engine
Generates normalized 0-100 scores representing the user's career profile.

This is CareerPilot AI's first unique innovation.

Career DNA is NOT Machine Learning.
Career DNA is a normalized representation of the user's profile
computed from skills, projects, experience, and learning commitment.

Every future engine reads Career DNA.

Formula:
  Skill score = sum(level_weight for each skill in category) / max_possible * 100
  Level weights: Beginner=1, Intermediate=2, Advanced=3, Expert=4
  Max possible = total_skills_in_category * 4

  Experience score = min(experience_years / 10, 1.0) * 100
  Projects score   = sum(difficulty_weight) / max_possible * 100
  Learning score   = min(weekly_hours / 40, 1.0) * 100
"""

from dataclasses import dataclass, asdict
from typing import Optional

# --- Constants -----------------------------------------------------------

LEVEL_WEIGHTS = {
    "Beginner": 1,
    "Intermediate": 2,
    "Advanced": 3,
    "Expert": 4,
}

DIFFICULTY_WEIGHTS = {
    "Beginner": 1,
    "Intermediate": 2,
    "Advanced": 3,
}

MAX_PROJECTS = 5  # Normalize projects score against 5 advanced projects

SKILL_CATEGORIES = {
    "PROGRAMMING": ["Python", "Java", "C++", "JavaScript", "Go", "Rust", "Kotlin", "Swift"],
    "DATA": ["SQL", "Pandas", "NumPy", "Excel", "Power BI", "Tableau"],
    "MACHINE_LEARNING": ["scikit-learn", "XGBoost", "TensorFlow", "PyTorch", "Keras"],
    "DEEP_LEARNING": ["CNNs", "RNNs", "Transformers", "NLP", "Computer Vision"],
    "DATABASES": ["MySQL", "PostgreSQL", "MongoDB", "Redis", "Elasticsearch"],
    "CLOUD": ["AWS", "GCP", "Azure", "Docker", "Kubernetes"],
    "DEVOPS": ["Git", "Linux", "CI/CD", "Terraform", "Ansible"],
    "VISUALIZATION": ["Matplotlib", "Seaborn", "Plotly", "D3.js"],
}


# --- Output Dataclass ----------------------------------------------------

@dataclass
class CareerDNA:
    """Normalized 0-100 scores for each career dimension."""
    programming: float = 0.0
    data: float = 0.0
    machine_learning: float = 0.0
    deep_learning: float = 0.0
    databases: float = 0.0
    cloud: float = 0.0
    devops: float = 0.0
    visualization: float = 0.0
    projects: float = 0.0
    experience: float = 0.0
    learning: float = 0.0

    def to_dict(self) -> dict:
        return {k: round(v, 1) for k, v in asdict(self).items()}


# --- Calculation ---------------------------------------------------------

def _category_score(skills: list[dict], category: str) -> float:
    """
    Compute normalized 0-100 score for one skill category.

    Args:
        skills: List of {'skill_name': str, 'category': str, 'level': str}
        category: The category key (e.g. 'PROGRAMMING')

    Returns:
        float: Score 0.0–100.0
    """
    cat_skills = SKILL_CATEGORIES.get(category, [])
    if not cat_skills:
        return 0.0

    max_possible = len(cat_skills) * LEVEL_WEIGHTS["Expert"]
    user_cat_skills = [s for s in skills if s.get("category") == category]

    earned = sum(LEVEL_WEIGHTS.get(s.get("level", "Beginner"), 1) for s in user_cat_skills)
    return round(min(earned / max_possible, 1.0) * 100, 1)


def _projects_score(projects: list[dict]) -> float:
    """
    Compute normalized 0-100 projects score.

    Args:
        projects: List of {'difficulty': str}

    Returns:
        float: Score 0.0–100.0
    """
    if not projects:
        return 0.0

    max_possible = MAX_PROJECTS * DIFFICULTY_WEIGHTS["Advanced"]
    earned = sum(DIFFICULTY_WEIGHTS.get(p.get("difficulty", "Beginner"), 1) for p in projects)
    return round(min(earned / max_possible, 1.0) * 100, 1)


def calculate_career_dna(
    skills: list[dict],
    projects: list[dict],
    experience_years: Optional[float],
    weekly_learning_hours: Optional[float],
) -> CareerDNA:
    """
    Calculate the Career DNA for a user.

    Args:
        skills: List of skill dicts with 'category' and 'level'.
        projects: List of project dicts with 'difficulty'.
        experience_years: Professional experience in years.
        weekly_learning_hours: Self-reported weekly learning commitment.

    Returns:
        CareerDNA: Normalized scores across 11 dimensions.
    """
    exp = experience_years or 0.0
    hours = weekly_learning_hours or 0.0

    return CareerDNA(
        programming=_category_score(skills, "PROGRAMMING"),
        data=_category_score(skills, "DATA"),
        machine_learning=_category_score(skills, "MACHINE_LEARNING"),
        deep_learning=_category_score(skills, "DEEP_LEARNING"),
        databases=_category_score(skills, "DATABASES"),
        cloud=_category_score(skills, "CLOUD"),
        devops=_category_score(skills, "DEVOPS"),
        visualization=_category_score(skills, "VISUALIZATION"),
        projects=_projects_score(projects),
        experience=round(min(exp / 10.0, 1.0) * 100, 1),
        learning=round(min(hours / 40.0, 1.0) * 100, 1),
    )
