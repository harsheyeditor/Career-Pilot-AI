import json
from typing import Dict, Any, List
from sqlalchemy.orm import Session
from app.services.profile_service import ProfileService
from app.ml.model_registry import registry
from app.feature_store.pipeline import process_inference_pipeline
from app.engines.career_engine.career_score import calculate_readiness_score
from app.engines.job_engine.skill_gap import analyze_skill_gap
from app.engines.recommendation_engine.roi_calculator import rank_skills_by_roi
from app.engines.recommendation_engine.generator import generate_skill_recommendations
from app.engines.roadmap_engine.builder import build_roadmap
from app.engines.explainability_engine.rule_reasons import explain_readiness
from app.engines.explainability_engine.feature_importance import extract_importance_rf
from app.engines.explainability_engine.reason_generator import generate_reasons
from app.engines.explainability_engine.confidence import get_top_matches, calculate_salary_confidence
from app.schemas.response import success_response, error_response

class CareerIntelligenceEngine:
    """
    Core orchestrator that handles the full Career Intelligence Analysis Pipeline:
    Profile -> Career DNA -> Feature Store -> Prediction -> Knowledge Engine -> Recommendations -> Report.
    """
    
    def __init__(self, db: Session):
        self.db = db
        self.profile_service = ProfileService(db)
        
    def analyze(self, profile_id: int) -> dict:
        """
        Runs the complete analysis pipeline for a given profile ID.
        """
        profile = self.profile_service.get_profile(profile_id)
        
        if not profile:
            raise ValueError("Profile not found")
        
        if not profile.career_dna_json or not profile.career_goal:
            raise ValueError("Profile is incomplete")

        # Prepare Inputs
        profile_dict = profile.model_dump()
        dna_dict = json.loads(profile.career_dna_json)
        target_role_id = profile.career_goal.dream_role
        current_skills = [s.name for s in profile.skills]
        
        # 1. Career Readiness & Skill Gap
        readiness = calculate_readiness_score(dna_dict, target_role_id)
        skill_gap = analyze_skill_gap(current_skills, target_role_id)
        readiness_explanation = explain_readiness(
            readiness["readiness_score"], 
            readiness["readiness_level"], 
            readiness["strengths"], 
            readiness["weaknesses"]
        )

        # 2. Recommendations & Roadmap
        ranked = rank_skills_by_roi(skill_gap["missing_required"], skill_gap["missing_preferred"])
        recs = generate_skill_recommendations(ranked, top_n=5)
        roadmap = build_roadmap(skill_gap["missing_required"], profile.career_goal.weekly_learning_hours)

        # 3. ML Predictions (Salary & Jobs)
        encoder = registry.get("feature_encoder")
        sal_model = registry.get("salary_model")
        job_model = registry.get("job_match_model")
        job_classes = registry.get("job_classes")
        
        encoded_array, _ = process_inference_pipeline(profile_dict, dna_dict, encoder)
        
        salary_pred = round(float(sal_model.predict(encoded_array)[0]), 1)
        sal_importances = extract_importance_rf(sal_model, encoder.feature_names_)
        sal_explain = generate_reasons(sal_importances)
        sal_confidence = calculate_salary_confidence(dna_dict)

        probs = job_model.predict_proba(encoded_array)
        top_matches = get_top_matches(probs, job_classes, top_k=3)
        job_importances = extract_importance_rf(job_model, encoder.feature_names_)
        job_explain = generate_reasons(job_importances)

        return {
            "report_id": profile_id,
            "status": "generated",
            "summary": f"Career Intelligence Report for {profile.full_name}",
            "readiness": readiness,
            "skill_gap": skill_gap,
            "readiness_explanation": readiness_explanation,
            "recommendations": recs,
            "roadmap": roadmap,
            "predictions": {
                "salary": {
                    "predicted_salary_lpa": salary_pred,
                    "confidence": sal_confidence,
                    "top_features": sal_explain["top_features"],
                    "reasons": sal_explain["text_reasons"]
                },
                "job_matches": {
                    "top_matches": top_matches,
                    "top_features": job_explain["top_features"],
                    "reasons": job_explain["text_reasons"]
                }
            },
            "engines_used": ["Career Engine", "Skill Gap Engine", "Recommendation Engine", "Roadmap Engine", "Explainability Engine", "ML Engine"]
        }
