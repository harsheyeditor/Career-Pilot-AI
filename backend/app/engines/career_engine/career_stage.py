"""
CareerPilot AI -- Career Stage Engine
Rule-based career stage classification. No ML. Pure logic.

This is the first intelligence engine in CareerPilot AI.

Rules (in priority order):
  Student          experience == 0 AND studying (graduation_year >= current year)
  Fresher          experience == 0
  Early Career     0 < experience < 1
  Junior           1 <= experience < 3
  Mid-level        3 <= experience < 7
  Senior           experience >= 7
  Career Switcher  current_role domain != dream_role domain (override)

The stage is stored on the profile and recalculated after every profile update.
"""

from datetime import datetime
from typing import Optional


# Domain keywords for career switch detection
TECH_DOMAINS = {
    "data": ["data scientist", "data analyst", "data engineer", "ml engineer", "ai engineer"],
    "software": ["software engineer", "backend developer", "frontend developer", "fullstack"],
    "devops": ["devops engineer", "cloud engineer", "sre", "platform engineer"],
    "management": ["product manager", "project manager", "scrum master"],
    "design": ["ui designer", "ux designer", "product designer"],
    "business": ["business analyst", "consultant", "marketing"],
}


def _get_domain(role: Optional[str]) -> Optional[str]:
    """Map a role string to its career domain."""
    if not role:
        return None
    role_lower = role.lower()
    for domain, keywords in TECH_DOMAINS.items():
        if any(kw in role_lower for kw in keywords):
            return domain
    return "other"


def calculate_career_stage(
    experience_years: Optional[float],
    graduation_year: Optional[int],
    current_role: Optional[str],
    dream_role: Optional[str],
) -> str:
    """
    Calculate the user's career stage using deterministic rules.

    Args:
        experience_years: Years of professional experience (0 = student/fresher).
        graduation_year: Academic graduation year (used to detect student status).
        current_role: The user's current job title.
        dream_role: The user's target/dream role (from career goals).

    Returns:
        str: One of: Student, Fresher, Early Career, Junior Professional,
                     Mid-level Professional, Senior Professional, Career Switcher.
    """
    exp = experience_years or 0.0
    current_year = datetime.now().year

    # Career Switcher: different domain between current and goal
    if current_role and dream_role:
        current_domain = _get_domain(current_role)
        dream_domain = _get_domain(dream_role)
        if current_domain and dream_domain and current_domain != dream_domain:
            return "Career Switcher"

    # Student: no experience and still studying
    if exp == 0 and graduation_year and graduation_year >= current_year:
        return "Student"

    # Fresher: graduated but no experience
    if exp == 0:
        return "Fresher"

    # Early Career: less than 1 year
    if exp < 1:
        return "Early Career"

    # Junior
    if exp < 3:
        return "Junior Professional"

    # Mid-level
    if exp < 7:
        return "Mid-level Professional"

    # Senior
    return "Senior Professional"
