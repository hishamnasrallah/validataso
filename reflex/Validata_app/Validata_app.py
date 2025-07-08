import logging
import sys
from contextlib import asynccontextmanager

import reflex as rx
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from starlette.middleware.sessions import SessionMiddleware

from .api.chat import router as chat_router
from .api.router import api_router
from .api.surveys import router as surveys_router
from .components import auth_page, survey_builder
from .components.pages import (
    analysis_page,
    profile_page,
    settings_page,
)
from .components.design_system import Button, Badge, BadgeVariant, Chat, Sidebar
from .core.config import settings
from .db.session import check_db_health, get_db, init_db
from .state import AppState
from . import design_system_demo_page

# Configure logging to stdout
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)

logger = logging.getLogger(__name__)

# Global OpenAI client
client = None


def initialize_openai_client():
    """Initialize database and OpenAI client (currently using direct Ollama calls)."""
    global client
    try:
        # Initialize database first
        init_db()

        # For now, use direct Ollama calls which are more reliable
        # OpenAI client integration can be added later if needed
        logger.info("Database initialized successfully")
        logger.info(
            f"Chat system will use direct Ollama calls to {settings.OLLAMA_BASE_URL} with model {settings.OLLAMA_MODEL}"
        )
        client = None  # Use direct calls instead of OpenAI client wrapper
        return True

    except Exception as e:
        logger.error(f"Failed to initialize database: {str(e)}")
        client = None
        return False


# Initialize client at module level - defer to background thread
logger.info("Database initialization will be handled by background thread...")
# Remove blocking module-level initialization


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan management"""
    global client
    try:
        # Try to initialize database in background, but don't block startup
        logger.info("Starting application lifespan...")

        # Initialize database with timeout protection
        try:
            import asyncio
            import threading

            def init_db_thread():
                try:
                    logger.info("Starting background database initialization...")
                    if client is None:
                        initialize_openai_client()
                except Exception as e:
                    logger.error(f"Background database initialization failed: {str(e)}")

            # Start database initialization in background thread
            init_thread = threading.Thread(target=init_db_thread, daemon=True)
            init_thread.start()
            logger.info("Database initialization started in background")

        except Exception as e:
            logger.error(f"Failed to start background initialization: {str(e)}")

    except Exception as e:
        logger.error(f"Failed to initialize during lifespan: {str(e)}")
    yield
    # Cleanup on shutdown
    logger.info("Application shutting down...")
    pass


fastapi_app = FastAPI(
    title="Survey & Chat Platform",
    description="Reflex-based Survey & Chat Platform API",
    version="1.0.0",
    lifespan=lifespan,
)

# Add session middleware for OAuth
fastapi_app.add_middleware(
    SessionMiddleware,
    secret_key=settings.JWT_SECRET_KEY,
    max_age=3600,  # 1 hour session lifetime
    same_site="lax",
)

# Set all CORS enabled origins
if settings.CORS_ORIGINS:
    fastapi_app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

# Register API routers
fastapi_app.include_router(api_router, prefix="/api/v1")
# Add simple survey and chat endpoints for testing
fastapi_app.include_router(surveys_router, prefix="/api/v1/simple")
fastapi_app.include_router(chat_router, prefix="/api/v1")


@fastapi_app.get("/liveness")
def liveness():
    """Simple liveness check that doesn't depend on any external services"""
    try:
        return {"status": "alive", "message": "Service is running"}
    except Exception as e:
        logger.error(f"Liveness check failed: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Liveness check failed: {str(e)}")


@fastapi_app.get("/readiness")
def readiness():
    """Readiness check that verifies database connectivity"""
    try:
        is_healthy = check_db_health()
        if not is_healthy:
            raise HTTPException(status_code=503, detail="Database is not ready")
        return {"status": "ready", "message": "Service is ready to handle requests"}
    except Exception as e:
        logger.error(f"Readiness check failed: {str(e)}")
        raise HTTPException(status_code=503, detail=f"Readiness check failed: {str(e)}")


@fastapi_app.get("/health/live")
def health_liveness():
    """Alternative health check endpoint for compatibility"""
    return liveness()


@fastapi_app.get("/health/ready")
def health_readiness():
    """Alternative health check endpoint for compatibility"""
    return readiness()


@fastapi_app.get("/db-test")
def db_test():
    """Test database connectivity"""
    try:
        with next(get_db()) as db:
            db.execute(text("SELECT 1"))
            return {"message": "Hello World", "database": "connected"}
    except Exception as e:
        logger.error(f"DB test failed: {str(e)}")
        raise HTTPException(status_code=500, detail=f"DB test failed: {str(e)}")


@fastapi_app.post("/initialize")
def initialize():
    """Initialize the application state"""
    try:
        success = initialize_openai_client()
        if success:
            return {
                "status": f"Successfully initialized database and client with base_url: {settings.OLLAMA_BASE_URL}"
            }
        else:
            return {
                "status": "Database initialized successfully, OpenAI client initialization failed"
            }
    except Exception as e:
        logger.error(f"Initialization failed: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Initialization failed: {str(e)}")


@fastapi_app.get("/")
def root():
    """Root endpoint without database dependency to prevent startup blocking"""
    try:
        return {"message": "Hello World", "status": "running"}
    except Exception as e:
        logger.error(f"Error in root endpoint: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal error")


# OpenAI-compatible models endpoint (nested under /api/v1)
@fastapi_app.get("/api/v1/v1/models")
def list_models_nested():
    return {
        "object": "list",
        "data": [
            {
                "id": settings.OLLAMA_MODEL,
                "object": "model",
                "created": 1677610602,
                "owned_by": "ollama",
            }
        ],
    }


# OpenAI-compatible models endpoint (root level)
@fastapi_app.get("/v1/models")
def list_models():
    return {
        "object": "list",
        "data": [
            {
                "id": settings.OLLAMA_MODEL,
                "object": "model",
                "created": 1677610602,
                "owned_by": "ollama",
            }
        ],
    }


# Reflex UI Components and Pages


def index() -> rx.Component:
    """Display main application page."""
    return rx.cond(
        AppState.is_authenticated,
        main_app(),
        auth_page(),
    )


def main_app() -> rx.Component:
    """Display main application layout with storybook preview design."""
    return rx.box(
        # Use the storybook preview layout structure
        rx.box(
            Sidebar(),
            rx.box(
                # Add TopNavigation at the top
                rx.box(
                    # Top navigation area
                    rx.box(
                        rx.hstack(
                            rx.box(
                                rx.text("Page name"),
                                rx.text("One Question Per Page"),
                                class_name="flex justify-between items-center"
                            ),
                            class_name="p-4 rounded-xl bg-[#f7f7f8]",
                            style={"flex": 1}
                        ),
                        class_name="p-4"
                    ),
                    # Main content area with chat
                    rx.box(
                        # Content area based on current page
                        rx.cond(
                            AppState.current_page == "surveys",
                            rx.hstack(
                                # Survey builder area
                                rx.box(
                                    survey_builder(),
                                    flex="1",
                                    min_width="400px",
                                    max_width="60%",
                                    height="calc(100vh - 100px)",
                                    overflow_y="auto",
                                    padding="1rem",
                                    border_right=f"1px solid {rx.color('gray', 6)}",
                                ),
                                # Chat area
                                rx.box(
                                    Chat(),
                                    flex="1",
                                    min_width="350px",
                                    height="calc(100vh - 100px)",
                                    overflow_y="auto",
                                    padding="1rem",
                                ),
                                width="100%",
                                height="calc(100vh - 100px)",
                                spacing="0",
                            ),
                            rx.cond(
                                AppState.current_page == "responses",
                                rx.hstack(
                                    # Responses view area
                                    rx.box(
                                        responses_view(),
                                        flex="1",
                                        min_width="400px",
                                        max_width="60%",
                                        height="calc(100vh - 100px)",
                                        overflow_y="auto",
                                        padding="1rem",
                                        border_right=f"1px solid {rx.color('gray', 6)}",
                                    ),
                                    # Chat area
                                    rx.box(
                                        Chat(),
                                        flex="1",
                                        min_width="350px",
                                        height="calc(100vh - 100px)",
                                        overflow_y="auto",
                                        padding="1rem",
                                    ),
                                    width="100%",
                                    height="calc(100vh - 100px)",
                                    spacing="0",
                                ),
                                rx.cond(
                                    AppState.current_page == "analysis",
                                    rx.hstack(
                                        # Analysis content area
                                        rx.box(
                                            analysis_page(),
                                            flex="1",
                                            min_width="400px",
                                            max_width="60%",
                                            height="calc(100vh - 100px)",
                                            overflow_y="auto",
                                            padding="1rem",
                                            border_right=f"1px solid {rx.color('gray', 6)}",
                                        ),
                                        # Chat area
                                        rx.box(
                                            Chat(),
                                            flex="1",
                                            min_width="350px",
                                            height="calc(100vh - 100px)",
                                            overflow_y="auto",
                                            padding="1rem",
                                        ),
                                        width="100%",
                                        height="calc(100vh - 100px)",
                                        spacing="0",
                                    ),
                                    rx.cond(
                                        AppState.current_page == "settings",
                                        rx.hstack(
                                            # Settings content area
                                            rx.box(
                                                settings_page(),
                                                flex="1",
                                                min_width="400px",
                                                max_width="60%",
                                                height="calc(100vh - 100px)",
                                                overflow_y="auto",
                                                padding="1rem",
                                                border_right=f"1px solid {rx.color('gray', 6)}",
                                            ),
                                            # Chat area
                                            rx.box(
                                                Chat(),
                                                flex="1",
                                                min_width="350px",
                                                height="calc(100vh - 100px)",
                                                overflow_y="auto",
                                                padding="1rem",
                                            ),
                                            width="100%",
                                            height="calc(100vh - 100px)",
                                            spacing="0",
                                        ),
                                        rx.cond(
                                            AppState.current_page == "profile",
                                            rx.hstack(
                                                # Profile content area
                                                rx.box(
                                                    profile_page(),
                                                    flex="1",
                                                    min_width="400px",
                                                    max_width="60%",
                                                    height="calc(100vh - 100px)",
                                                    overflow_y="auto",
                                                    padding="1rem",
                                                    border_right=f"1px solid {rx.color('gray', 6)}",
                                                ),
                                                # Chat area
                                                rx.box(
                                                    Chat(),
                                                    flex="1",
                                                    min_width="350px",
                                                    height="calc(100vh - 100px)",
                                                    overflow_y="auto",
                                                    padding="1rem",
                                                ),
                                                width="100%",
                                                height="calc(100vh - 100px)",
                                                spacing="0",
                                            ),
                                            # Default fallback to surveys with chat
                                            rx.hstack(
                                                rx.box(
                                                    survey_builder(),
                                                    flex="1",
                                                    min_width="400px",
                                                    max_width="60%",
                                                    height="calc(100vh - 100px)",
                                                    overflow_y="auto",
                                                    padding="1rem",
                                                    border_right=f"1px solid {rx.color('gray', 6)}",
                                                ),
                                                # Chat area
                                                rx.box(
                                                    Chat(),
                                                    flex="1",
                                                    min_width="350px",
                                                    height="calc(100vh - 100px)",
                                                    overflow_y="auto",
                                                    padding="1rem",
                                                ),
                                                width="100%",
                                                height="calc(100vh - 100px)",
                                                spacing="0",
                                            ),
                                        ),
                                    ),
                                ),
                            ),
                        ),
                        height="calc(100vh - 100px)",
                    ),
                ),
                # Responsive margin for sidebar
                margin_left=rx.cond(AppState.sidebar_collapsed, "60px", "280px"),
                transition="margin-left 0.3s ease",
                width=rx.cond(
                    AppState.sidebar_collapsed, "calc(100vw - 60px)", "calc(100vw - 280px)"
                ),
                height="100vh",
            ),
            class_name="preview",
            width="100vw",
            height="100vh",
            spacing="0",
        ),
        width="100vw",
        height="100vh",
        overflow="hidden",
        on_mount=AppState.load_saved_surveys,
    )


def responses_view() -> rx.Component:
    """Responses view for the selected survey"""
    return rx.vstack(
        rx.heading("💬 Survey Responses", size="6", margin_bottom="1rem"),
        # Survey selector
        rx.cond(
            AppState.saved_surveys.length() > 0,
            rx.hstack(
                rx.text("Survey:", size="3", weight="medium"),
                rx.select(
                    [],
                    value=rx.cond(
                        AppState.current_survey.title != "", AppState.current_survey.title, ""
                    ),
                    placeholder="Select survey",
                    size="2",
                    on_change=lambda title: AppState.select_survey_by_title(title),
                ),
                width="100%",
                align_items="center",
                spacing="3",
                margin_bottom="1rem",
            ),
        ),
        # Responses table
        rx.cond(
            AppState.response_data.length() > 0,
            rx.box(
                rx.scroll_area(
                    rx.table.root(
                        rx.table.header(
                            rx.table.row(
                                rx.table.column_header_cell("Response ID", min_width="120px"),
                                rx.table.column_header_cell("Submitted", min_width="100px"),
                                rx.table.column_header_cell("Status", min_width="80px"),
                                rx.table.column_header_cell("Actions", min_width="80px"),
                            ),
                        ),
                        rx.table.body(
                            rx.foreach(
                                AppState.response_data.to(list),
                                lambda response, idx: rx.table.row(
                                    rx.table.row_header_cell(
                                        "Response ID",  # Simplified for now since response is dict
                                        max_width="120px",
                                        overflow="hidden",
                                        text_overflow="ellipsis",
                                    ),
                                    rx.table.cell(
                                        "Submitted",  # Simplified for now since response is dict
                                        white_space="nowrap",
                                    ),
                                    rx.table.cell(
                                        Badge("Complete", variant=BadgeVariant.SUCCESS),
                                    ),
                                    rx.table.cell(
                                        Button(
                                            "View",
                                            size="2",
                                            variant="outline",
                                            on_click=AppState.view_response_details("response_id"),
                                        ),
                                    ),
                                ),
                            ),
                        ),
                        width="100%",
                        size="2",
                    ),
                    type="auto",
                    scrollbars="horizontal",
                ),
                border=f"1px solid {rx.color('gray', 6)}",
                border_radius="8px",
                overflow="hidden",
                width="100%",
            ),
            rx.box(
                rx.vstack(
                    rx.icon("message-square", size=48, color=rx.color("gray", 8)),
                    rx.heading("No responses yet", size="4", color=rx.color("gray", 10)),
                    rx.text("Select a survey to view its responses", color=rx.color("gray", 9)),
                    spacing="3",
                    align_items="center",
                ),
                padding="4rem",
                text_align="center",
                width="100%",
            ),
        ),
        width="100%",
        spacing="4",
    )


@fastapi_app.get("/design-system-demo")
def design_system_demo_route():
    return design_system_demo_page()


# Create the Reflex app with FastAPI integration
app = rx.App(
    api_transformer=fastapi_app,
    theme=rx.theme(
        appearance="light",
        accent_color="blue",
        gray_color="slate",
        radius="medium",
        scaling="100%",
    ),
)

# Add the main page
app.add_page(index, route="/", title="Validata - Create surveys through conversation")
