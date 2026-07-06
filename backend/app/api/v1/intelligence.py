from fastapi import APIRouter, Depends, HTTPException
from typing import Dict, Any, List
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.database.session import get_db

from app.engines.career_engine.career_score import calculate_readiness_score
from app.engines.job_engine.skill_gap import analyze_skill_gap
from app.engines.recommendation_engine.roi_calculator import rank_skills_by_roi
from app.engines.recommendation_engine.generator import generate_skill_recommendations
from app.engines.roadmap_engine.builder import build_roadmap
from app.engines.explainability_engine.rule_reasons import explain_readiness, explain_next_actions

router = APIRouter(tags=["Intelligence"])

class AnalyzeRequest(BaseModel):
    profile_dict: Dict[str, Any]
    career_dna: Dict[str, Any]
    target_role_id: str
    current_skills: List[str]

class RoadmapRequest(BaseModel):
    target_skills: List[str]
    weekly_hours: int = 10

@router.post("/analyze")
async def analyze_profile(request: AnalyzeRequest):
    try:
        readiness = calculate_readiness_score(request.career_dna, request.target_role_id)
        skill_gap = analyze_skill_gap(request.current_skills, request.target_role_id)
        
        explanation = explain_readiness(
            readiness["readiness_score"], 
            readiness["readiness_level"], 
            readiness["strengths"], 
            readiness["weaknesses"]
        )
        
        return success_response(data={
            "readiness": readiness,
            "skill_gap": skill_gap,
            "explanation": explanation,
            "next_action": explain_next_actions(skill_gap["missing_required"])
        })
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

class RecommendationRequest(BaseModel):
    missing_required: List[str]
    missing_preferred: List[str]

class ReportResponse(BaseModel):
    report_id: int
    status: str
    summary: str
    readiness: dict
    skill_gap: dict
    readiness_explanation: str
    recommendations: List[dict]
    roadmap: dict
    predictions: dict
    engines_used: List[str]

@router.post("/recommendations", summary="Get Skill Recommendations", response_model=Dict[str, List[dict]])
async def get_recommendations(request: RecommendationRequest):
    """Generates ROI-ranked learning recommendations based on missing skills."""
    try:
        ranked = rank_skills_by_roi(request.missing_required, request.missing_preferred)
        recs = generate_skill_recommendations(ranked, top_n=5)
        return success_response(data={"recommendations": recs})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/roadmap", summary="Generate Learning Roadmap", response_model=dict)
async def generate_roadmap(request: RoadmapRequest):
    """Builds a dependency-aware weekly learning schedule for target skills."""
    try:
        roadmap = build_roadmap(request.target_skills, request.weekly_hours)
        return success_response(data=roadmap)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

from app.core.intelligence import CareerIntelligenceEngine
from app.schemas.response import success_response, error_response

def get_career_engine(db: Session = Depends(get_db)) -> CareerIntelligenceEngine:
    return CareerIntelligenceEngine(db)

@router.get("/report/{profile_id}", summary="Generate Full Career Report")
async def get_report(
    profile_id: int, 
    engine: CareerIntelligenceEngine = Depends(get_career_engine), 
):
    """Orchestrates all intelligence and ML engines to generate a comprehensive career report."""
    try:
        report_data = engine.analyze(profile_id)
        return success_response(data=report_data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/compare", summary="Compare Two Career Roles", response_model=dict)
async def compare_roles(role_a: str, role_b: str):
    """Performs a comparative analysis between two roles."""
    try:
        from app.engines.job_engine.skill_gap import load_role_kb
        kb_a = load_role_kb(role_a)
        kb_b = load_role_kb(role_b)
        
        req_a = set(kb_a.get("required_skills", []))
        req_b = set(kb_b.get("required_skills", []))
        
        overlap = list(req_a.intersection(req_b))
        missing_if_a_to_b = list(req_b - req_a)
        missing_if_b_to_a = list(req_a - req_b)
        
        sal_a = kb_a.get("salary_range_lpa", {}).get("median", 0)
        sal_b = kb_b.get("salary_range_lpa", {}).get("median", 0)
        
        return success_response(data={
            "role_a": {
                "id": kb_a.get("role_id"),
                "title": kb_a.get("title"),
                "salary_median": sal_a,
                "difficulty": kb_a.get("difficulty")
            },
            "role_b": {
                "id": kb_b.get("role_id"),
                "title": kb_b.get("title"),
                "salary_median": sal_b,
                "difficulty": kb_b.get("difficulty")
            },
            "comparison": {
                "salary_difference": round(abs(sal_a - sal_b), 1),
                "higher_salary": kb_a.get("title") if sal_a > sal_b else kb_b.get("title") if sal_b > sal_a else "Equal",
                "skill_overlap": overlap,
                "overlap_percentage": round(len(overlap) / max(len(req_a), len(req_b), 1) * 100, 1),
                "to_transition_a_to_b": missing_if_a_to_b,
                "to_transition_b_to_a": missing_if_b_to_a
            }
        })
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="One or both roles not found in Knowledge Base.")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
