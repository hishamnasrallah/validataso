from functools import lru_cache

from dotenv import load_dotenv
from pydantic import ConfigDict
from pydantic_settings import BaseSettings

# Load environment variables from .env file
load_dotenv()


class Settings(BaseSettings):
    model_config = ConfigDict(env_file=".env", case_sensitive=True, extra="ignore")

    # API Settings
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "Survey & Chat Platform"

    # Database Settings
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "postgres"
    POSTGRES_DB: str = "Validata"
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: str = "5432"

    # Security Settings
    JWT_SECRET: str = "devsecret"

    # CORS Settings
    CORS_ORIGINS: list[str] = [
        "http://137.184.43.233:8000",  # Production IP
        "http://137.184.43.233:3000",  # Production frontend
        "http://localhost:8501",  # Streamlit UI
        "http://localhost:3000",  # Development
    ]

    # API settings
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000

    # Optional settings with defaults
    DEBUG: bool = False

    # JWT Settings
    JWT_SECRET_KEY: str = "a_very_secret_key"  # Should be in .env
    JWT_REFRESH_SECRET_KEY: str = "a_very_refresh_secret_key"  # Should be in .env
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15
    REFRESH_TOKEN_EXPIRE_DAYS: int = 30
    ARGON2_SALT_SIZE: int = 16  # Not directly used by JWT, but good for Argon2 context

    # Google OAuth Settings - Should be in .env
    GOOGLE_CLIENT_ID: str = "YOUR_GOOGLE_CLIENT_ID"
    GOOGLE_CLIENT_SECRET: str = "YOUR_GOOGLE_CLIENT_SECRET"
    GOOGLE_REDIRECT_URI: str = "http://137.184.43.233:8000/api/v1/auth/google/callback"
    FRONTEND_ONLY: bool = False

    # Ollama / OpenAI settings
    OLLAMA_BASE_URL: str = "http://localhost:11434/v1"
    OLLAMA_MODEL: str = "deepseek-r1:latest"
    TESTING: bool = False

    # OpenAI settings for mock connection
    OPENAI_API_KEY: str = (
        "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"
    )
    OPENAI_BASE_URL: str = "https://api.openai.com/v1"
    OPENAI_MODEL: str = "gpt-4o-mini"

    # WebSocket settings
    WEBSOCKET_ENABLED: bool = True
    WEBSOCKET_PATH: str = "/ws"
    WEBSOCKET_PING_INTERVAL: int = 30
    WEBSOCKET_PING_TIMEOUT: int = 10

    @property
    def DATABASE_URL(self) -> str:
        """Construct database URL from settings."""
        return f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"


@lru_cache()
def get_settings() -> Settings:
    """Return cached settings instance. Use this instead of creating Settings() directly."""
    try:
        return Settings()
    except Exception as e:
        raise RuntimeError(f"Failed to load settings: {e!s}")


# Create a global settings instance
settings = get_settings()
