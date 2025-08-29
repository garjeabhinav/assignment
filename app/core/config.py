from pydantic import BaseModel
import os

class Settings(BaseModel):
    PROJECT_NAME: str = "AI-Powered Customer Review Insights (NLP-only)"
    API_V1_STR: str = "/api/v1"
    STORAGE_PATH: str = os.getenv("STORAGE_PATH", "data/insights.json")

settings = Settings()
