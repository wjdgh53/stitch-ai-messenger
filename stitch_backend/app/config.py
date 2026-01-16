from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    # Server
    ENV: str = "development"
    DEBUG: bool = True

    # Firebase
    FIREBASE_PROJECT_ID: str = "nomadjingu-3e038"
    GOOGLE_APPLICATION_CREDENTIALS: str = "./service-account.json"

    # Gemini
    GEMINI_API_KEY: str = ""

    # LangSmith
    LANGCHAIN_API_KEY: str = ""
    LANGCHAIN_PROJECT: str = "stitch-ai-meetingroom"
    LANGCHAIN_TRACING_V2: bool = True
    LANGCHAIN_ENDPOINT: str = "https://api.smith.langchain.com"

    class Config:
        env_file = ".env"


@lru_cache()
def get_settings():
    return Settings()


settings = get_settings()
