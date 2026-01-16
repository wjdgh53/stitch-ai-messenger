from pydantic_settings import BaseSettings
from functools import lru_cache
from typing import Optional, List


class Settings(BaseSettings):
    # Server
    ENV: str = "development"
    DEBUG: bool = True
    CORS_ORIGINS: str = '["http://localhost:3000","http://localhost:8080"]'

    # Firebase (Optional - service account path)
    FIREBASE_PROJECT_ID: str = "nomadjingu-3e038"
    GOOGLE_APPLICATION_CREDENTIALS: Optional[str] = None

    # Gemini (Google AI)
    GOOGLE_API_KEY: str = ""

    # LangSmith
    LANGCHAIN_API_KEY: str = ""
    LANGCHAIN_PROJECT: str = "stitch-ai-messenger"
    LANGCHAIN_TRACING_V2: bool = True
    LANGCHAIN_ENDPOINT: str = "https://api.smith.langchain.com"

    class Config:
        env_file = ".env"


@lru_cache()
def get_settings():
    return Settings()


settings = get_settings()
