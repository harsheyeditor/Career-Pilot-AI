from fastapi import APIRouter, HTTPException
from typing import Dict, Any, List
from pydantic import BaseModel
import pandas as pd

from app.ml.model_registry import registry
from app.feature_store.pipeline import process_inference_pipeline
from app.engines.explainability_engine.feature_importance import extract_importance_rf
from app.engines.explainability_engine.reason_generator import generate_reasons
from app.engines.explainability_engine.confidence import get_top_matches

router = APIRouter(tags=["Predict"])

class PredictRequest(BaseModel):
    profile_dict: Dict[str, Any]
    career_dna: Dict[str, Any]

class SalaryResponse(BaseModel):
    predicted_salary_lpa: float
    reasons: List[str]

class JobMatchResponse(BaseModel):
    top_matches: List[Dict[str, Any]]
    reasons: List[str]

@router.post("/salary", response_model=SalaryResponse)
async def predict_salary(request: PredictRequest):
    try:
        # Load models
        encoder = registry.get("feature_encoder")
        model = registry.get("salary_model")
        
        # Process features
        encoded_array, df = process_inference_pipeline(request.profile_dict, request.career_dna, encoder)
        
        # Predict
        salary_pred = model.predict(encoded_array)[0]
        
        # Explain
        importances = extract_importance_rf(model, encoder.feature_names_)
        reasons = generate_reasons(importances)
        
        return SalaryResponse(
            predicted_salary_lpa=round(float(salary_pred), 1),
            reasons=reasons
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/jobs", response_model=JobMatchResponse)
async def predict_jobs(request: PredictRequest):
    try:
        # Load models
        encoder = registry.get("feature_encoder")
        model = registry.get("job_match_model")
        classes = registry.get("job_classes")
        
        # Process features
        encoded_array, df = process_inference_pipeline(request.profile_dict, request.career_dna, encoder)
        
        # Predict (probabilities)
        probs = model.predict_proba(encoded_array)
        top_matches = get_top_matches(probs, classes, top_k=3)
        
        # Explain
        importances = extract_importance_rf(model, encoder.feature_names_)
        reasons = generate_reasons(importances)
        
        return JobMatchResponse(
            top_matches=top_matches,
            reasons=reasons
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
