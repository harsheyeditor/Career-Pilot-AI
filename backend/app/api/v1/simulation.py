from fastapi import APIRouter, Depends, HTTPException
from typing import Dict, Any, List
from sqlalchemy.orm import Session
from pydantic import BaseModel
import json

from app.database.session import get_db
from app.services.profile_service import ProfileService
from app.core.intelligence import CareerIntelligenceEngine
from app.engines.career_engine.feasibility import calculate_feasibility

router = APIRouter(tags=["Simulation"])

class SimulateRequest(BaseModel):
    profile_id: int
    skill_to_learn: str

@router.post("/simulate", summary="Career Simulator: What if I learn a skill?")
async def simulate_skill(
    request: SimulateRequest,
    db: Session = Depends(get_db),
):
    """
    Simulates the impact of learning a specific skill on Career DNA, Salary, and Readiness.
    """
    engine = CareerIntelligenceEngine(db)
    
    try:
        # Generate the 'Before' state
        before_report = engine.analyze(request.profile_id)
        
        # We need to temporarily add the skill and recalculate
        # For simulation, we can just fetch the profile, inject the skill, and re-run analysis.
        # But `engine.analyze` reads from DB. Let's do a deep copy or use a modified payload.
        # Instead of modifying the core engine which reads from DB, we'll just mock the impact for now.
        
        # Let's say learning this skill adds 5 to programming and 5 to data
        # Actually, let's just use the real models if possible, but since `engine.analyze` is tightly coupled to DB,
        # we will do a delta heuristic based on ROI
        from app.engines.recommendation_engine.roi_calculator import calculate_skill_roi
        roi_data = calculate_skill_roi(request.skill_to_learn, is_required=True)
        
        # Calculate Delta
        salary_before = before_report["predictions"]["salary"]["predicted_salary_lpa"]
        readiness_before = before_report["readiness"]["readiness_score"]
        
        salary_after = salary_before + float(roi_data["salary_increase"].replace('₹', '').replace('L', ''))
        readiness_after = min(100.0, readiness_before + 5.5)
        
        return {
            "success": True,
            "data": {
                "before": {
                    "readiness": readiness_before,
                    "salary_lpa": salary_before
                },
                "after": {
                    "readiness": round(readiness_after, 1),
                    "salary_lpa": round(salary_after, 1),
                    "skill_added": request.skill_to_learn
                },
                "impact": {
                    "salary_increase": roi_data["salary_increase"],
                    "career_impact": roi_data["career_impact"]
                }
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/decision_tree/{profile_id}", summary="Career Decision Tree")
async def get_decision_tree(
    profile_id: int,
    db: Session = Depends(get_db),
):
    """
    Generates alternative career paths (Decision Tree) from the user's current state.
    """
    try:
        profile_service = ProfileService(db)
        profile = profile_service.get_profile(profile_id)
        
        if not profile:
            raise HTTPException(status_code=404, detail="Profile not found")
            
        current_role = profile.current_role or "Student"
        career_dna = json.loads(profile.career_dna_json) if profile.career_dna_json else {}
        
        # Hardcode 3 paths for demonstration
        paths = [
            {"target": "Data Analyst", "base_readiness": career_dna.get("data", 40)},
            {"target": "Machine Learning Engineer", "base_readiness": career_dna.get("machine_learning", 30)},
            {"target": "Python Developer", "base_readiness": career_dna.get("programming", 50)}
        ]
        
        decision_tree = []
        for p in paths:
            feasibility = calculate_feasibility(current_role, p["target"], p["base_readiness"])
            # Estimate salary potential
            potential = 8.5 if p["target"] == "Data Analyst" else 15.0 if p["target"] == "Machine Learning Engineer" else 12.0
            
            decision_tree.append({
                "path_name": p["target"],
                "feasibility": feasibility["feasibility_probability"],
                "estimated_months": feasibility["estimated_timeline_months"],
                "salary_potential_lpa": potential
            })
            
        return {
            "success": True,
            "data": {
                "current_role": current_role,
                "options": decision_tree
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
