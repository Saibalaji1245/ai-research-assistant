from pydantic_settings import BaseSettings
import os

class Settings(BaseSettings):
    PROJECT_NAME: str = "AI Research & Knowledge Assistant"
    DATABASE_URL: str = "sqlite:///./ai_research_assistant.db"
    UPLOAD_DIR: str = "data/docs"
    VECTOR_DB_DIR: str = "data/vector_db"
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")

    class Config:
        env_file = ".env"

settings = Settings()

# Ensure directories exist
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
os.makedirs(settings.VECTOR_DB_DIR, exist_ok=True)
