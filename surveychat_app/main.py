from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import reflex as rx
from .api.surveys import router as surveys_router
from .db.session import init_db

# Create FastAPI app
api = FastAPI(
    title="SurveyChat API",
    description="Survey creation and chat API",
    version="1.0.0"
)

# Add CORS middleware
api.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
api.include_router(surveys_router, prefix="/api", tags=["surveys"])

# Create database tables on startup
@api.on_event("startup")
async def startup_event():
    """Initialize database tables on startup"""
    try:
        init_db()
        print("Database tables created successfully")
    except Exception as e:
        print(f"Error creating database tables: {e}")

# Create Reflex app (simplified for now)
app = rx.App()

# Export the FastAPI app for testing
__all__ = ["api", "app"] 