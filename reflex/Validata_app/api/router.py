from fastapi import APIRouter
from .endpoints import auth, surveys, admin, analytics

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(surveys.router, prefix="/surveys", tags=["surveys"])
api_router.include_router(admin.router, prefix="/admin", tags=["admin"])
api_router.include_router(analytics.router, prefix="/analytics", tags=["analytics"])

# Future endpoints will be included here
# Example: api_router.include_router(example_module.router, prefix="/example", tags=["example"])
