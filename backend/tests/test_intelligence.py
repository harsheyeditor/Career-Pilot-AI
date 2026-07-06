import pytest
from app.engines.career_engine.career_score import calculate_readiness_score
from app.engines.job_engine.skill_gap import analyze_skill_gap
from app.engines.recommendation_engine.roi_calculator import calculate_skill_roi, rank_skills_by_roi
from app.engines.roadmap_engine.builder import build_roadmap

def test_career_score():
    dna = {
        "programming": 80,
        "machine_learning": 90,
        "deep_learning": 70
    }
    # ml_engineer expects heavily on ML and programming
    result = calculate_readiness_score(dna, "ml_engineer")
    assert "readiness_score" in result
    assert result["readiness_score"] > 0
    assert "Machine Learning Engineer" in result["role_title"]

def test_skill_gap():
    current_skills = ["Python", "SQL", "Git"]
    result = analyze_skill_gap(current_skills, "ml_engineer")
    assert "Python" in result["possessed_skills"]
    assert "Machine Learning" in result["missing_required"]
    assert "gap_score_percentage" in result

def test_roi_calculator():
    # Python is required -> High ROI
    result = calculate_skill_roi("Python", is_required=True)
    assert result["roi_score"] > 50
    assert result["skill"] == "Python"
    
    # Missing ML and Docker
    ranked = rank_skills_by_roi(["Machine Learning"], ["Docker"])
    assert len(ranked) == 2
    assert ranked[0]["is_required"] == True # ML should rank higher as it's required

def test_roadmap_builder():
    target_skills = ["Python", "Pandas", "Machine Learning"]
    # Should schedule Python first, then Pandas, then ML due to prerequisites
    result = build_roadmap(target_skills, weekly_hours=20)
    
    assert "total_weeks" in result
    assert len(result["roadmap"]) >= 1
    
    # Python should be in the first week
    first_week_skills = result["roadmap"][0]["skills"]
    assert "Python" in first_week_skills
