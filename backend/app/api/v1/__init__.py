from fastapi import APIRouter

from app.api.v1 import status, profile, knowledge, predict, intelligence, simulation, admin, auth

router = APIRouter()

router.include_router(status.router, prefix="/status")
router.include_router(auth.router, prefix="/auth")
router.include_router(profile.router, prefix="/profile")
router.include_router(knowledge.router, prefix="/knowledge")
router.include_router(predict.router, prefix="/predict")
router.include_router(intelligence.router, prefix="/intelligence")
router.include_router(simulation.router, prefix="/intelligence")
router.include_router(admin.router, prefix="/admin")
