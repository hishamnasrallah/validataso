import reflex as rx
import os

# Set explicit URLs for all endpoints to ensure consistency
api_url = str(os.getenv("REFLEX_API_URL", "https://localhost:8000/"))
backend_host = str(os.getenv("REFLEX_BACKEND_HOST", "localhost"))
backend_port = int(os.getenv("REFLEX_BACKEND_PORT", "8000"))
frontend_port = int(os.getenv("REFLEX_FRONTEND_PORT", "3000"))
#frontend_path = ""
websocket_url= str(os.getenv("REFLEX_WEBSOCKET_URL", "wss://localhost:8000/_event"))

config = rx.Config(
    app_name="surveychat_app",
    # Force all URLs to use the same endpoint through Caddy
    api_url=api_url,
    deploy_url=api_url,
    frontend_url=api_url,
    cors_allowed_origins=["*"],
    # Explicitly set the WebSocket URL with port
    websocket_url=websocket_url,
    backend_host=backend_host,
    backend_port=backend_port,
    frontend_port=frontend_port,
    plugins=[rx.plugins.TailwindV3Plugin()],
    log_level="debug",
    # Disable Reflex branding for self-hosted deployment
    show_built_with_reflex=False,
)
