from fastapi import APIRouter
from app.api.endpoints import freshers, assessments

api_router = APIRouter()
api_router.include_router(freshers.router, prefix="/freshers", tags=["freshers"])
api_router.include_router(assessments.router, prefix="/assessments", tags=["assessments"])
