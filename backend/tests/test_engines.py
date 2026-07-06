"""CareerPilot AI -- Engine Tests"""

from app.engines.career_engine.career_stage import calculate_career_stage
from app.engines.career_engine.career_dna import calculate_career_dna

def test_career_stage_student():
    stage = calculate_career_stage(
        experience_years=0,
        graduation_year=2030,
        current_role=None,
        dream_role="Data Scientist"
    )
    assert stage == "Student"

def test_career_stage_fresher():
    stage = calculate_career_stage(
        experience_years=0,
        graduation_year=2022,
        current_role=None,
        dream_role="Data Scientist"
    )
    assert stage == "Fresher"

def test_career_stage_switch():
    stage = calculate_career_stage(
        experience_years=5,
        graduation_year=2018,
        current_role="Marketing Manager",
        dream_role="Data Scientist"
    )
    assert stage == "Career Switcher"

def test_career_dna_programming():
    # Only 1 expert skill, max possible is length(PROGRAMMING)*4 = 8*4=32
    # Expert = 4. Score = 4/32 = 12.5%
    dna = calculate_career_dna(
        skills=[{"category": "PROGRAMMING", "level": "Expert"}],
        projects=[],
        experience_years=0,
        weekly_learning_hours=0
    )
    assert dna.programming == 12.5

def test_career_dna_experience():
    # 5 years out of 10 max = 50%
    dna = calculate_career_dna(
        skills=[],
        projects=[],
        experience_years=5.0,
        weekly_learning_hours=0
    )
    assert dna.experience == 50.0

def test_career_dna_learning():
    # 20 hours out of 40 max = 50%
    dna = calculate_career_dna(
        skills=[],
        projects=[],
        experience_years=0,
        weekly_learning_hours=20.0
    )
    assert dna.learning == 50.0

def test_career_dna_projects():
    # 1 advanced project (weight 3). Max is 5 projects * weight 3 = 15. 
    # Score = 3/15 = 20%
    dna = calculate_career_dna(
        skills=[],
        projects=[{"difficulty": "Advanced"}],
        experience_years=0,
        weekly_learning_hours=0
    )
    assert dna.projects == 20.0
