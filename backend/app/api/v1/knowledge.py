"""CareerPilot AI -- Knowledge Base Endpoints"""

from fastapi import APIRouter
from app.knowledge.loader import knowledge_loader

router = APIRouter(tags=["Knowledge Base"])


@router.get("/roles")
def get_roles():
    """Get all available career roles from the knowledge base."""
    return {"roles": knowledge_loader.load_roles()}


@router.get("/skills")
def get_skills():
    """Get the complete skill taxonomy from the knowledge base."""
    return knowledge_loader.load_skills()
