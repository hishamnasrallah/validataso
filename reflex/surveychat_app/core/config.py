from pydantic_settings import BaseSettings
from pydantic import Field
from pydantic import ConfigDict
from functools import lru_cache
from typing import List
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Settings(BaseSettings):
    model_config = ConfigDict(env_file=".env", case_sensitive=True, extra="ignore")
    
    # API Settings
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "Survey & Chat Platform"

    # Database Settings
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_HOST: str = "localhost"  # Default to 'localhost' for local development
    POSTGRES_PORT: str = "5432"

    # Security Settings
    JWT_SECRET: str = Field(default="devsecret", env="JWT_SECRET")

    # CORS Settings
    CORS_ORIGINS: List[str] = [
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
    FRONTEND_ONLY: bool = Field(default=False, env="FRONTEND_ONLY")

    # Ollama / OpenAI settings
    OLLAMA_BASE_URL: str = "http://localhost:11434/v1"
    OLLAMA_MODEL: str = "deepseek-r1:latest"
    TESTING: bool = Field(default=False, env="TESTING")

    @property
    def DATABASE_URL(self) -> str:
        """Construct database URL from settings."""
        return f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"


@lru_cache()
def get_settings() -> Settings:
    """
    Returns cached settings instance.
    Use this instead of creating Settings() directly to avoid multiple env file reads.
    """
    try:
        return Settings()
    except Exception as e:
        raise RuntimeError(f"Failed to load settings: {str(e)}")


# Create a global settings instance
settings = get_settings()
