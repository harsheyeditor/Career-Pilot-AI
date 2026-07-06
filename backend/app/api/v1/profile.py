"""CareerPilot AI -- Profile API Endpoints"""

import json
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.profile import (
    FullProfileResponse,
    PersonalUpdate,
    AcademicUpdate,
    ProfessionalUpdate,
    SkillCreate,
    ProjectCreate,
    CertificationCreate,
    GoalUpdate,
    CareerDNAResponse,
    CompletionResponse,
)
from app.services.profile_service import ProfileService

router = APIRouter(tags=["Profile"])


from app.schemas.response import success_response, error_response

def get_profile_service(db: Session = Depends(get_db)) -> ProfileService:
    return ProfileService(db)

@router.get("")
def get_full_profile(
    service: ProfileService = Depends(get_profile_service),
):
    profile = service.get_profile(1)
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    return success_response(data=FullProfileResponse.model_validate(profile).model_dump())

@router.put("/personal")
def update_personal_info(
    request: PersonalUpdate,
    service: ProfileService = Depends(get_profile_service),
):
    updated = service.update_section(1, request.model_dump(exclude_unset=True))
    return success_response(data=FullProfileResponse.model_validate(updated).model_dump())

@router.put("/academic")
def update_academic_info(
    request: AcademicUpdate,
    service: ProfileService = Depends(get_profile_service),
):
    updated = service.update_section(1, request.model_dump(exclude_unset=True))
    return success_response(data=FullProfileResponse.model_validate(updated).model_dump())

@router.put("/professional")
def update_professional_info(
    request: ProfessionalUpdate,
    service: ProfileService = Depends(get_profile_service),
):
    updated = service.update_section(1, request.model_dump(exclude_unset=True))
    return success_response(data=FullProfileResponse.model_validate(updated).model_dump())

@router.post("/skills")
def update_skills(
    skills: list[SkillCreate],
    service: ProfileService = Depends(get_profile_service),
):
    updated = service.replace_skills(1, [s.model_dump() for s in skills])
    return success_response(data=FullProfileResponse.model_validate(updated).model_dump())

@router.post("/projects")
def update_projects(
    projects: list[ProjectCreate],
    service: ProfileService = Depends(get_profile_service),
):
    updated = service.replace_projects(1, [p.model_dump() for p in projects])
    return success_response(data=FullProfileResponse.model_validate(updated).model_dump())

@router.post("/certifications")
def update_certifications(
    certifications: list[CertificationCreate],
    service: ProfileService = Depends(get_profile_service),
):
    updated = service.replace_certifications(1, [c.model_dump() for c in certifications])
    return success_response(data=FullProfileResponse.model_validate(updated).model_dump())

@router.put("/goals")
def update_goals(
    request: GoalUpdate,
    service: ProfileService = Depends(get_profile_service),
):
    updated = service.upsert_goal(1, request.model_dump(exclude_unset=True))
    return success_response(data=FullProfileResponse.model_validate(updated).model_dump())

@router.get("/career-dna")
def get_career_dna(
    service: ProfileService = Depends(get_profile_service),
):
    profile = service.get_profile(1)
    if not profile or not profile.career_dna_json:
        return success_response(data=CareerDNAResponse().model_dump())
    
    dna_dict = json.loads(profile.career_dna_json)
    return success_response(data=CareerDNAResponse(**dna_dict).model_dump())

@router.get("/completion")
def get_completion(
    service: ProfileService = Depends(get_profile_service),
):
    status = service.get_completion_status(1)
    return success_response(data=CompletionResponse(**status).model_dump())
