from pydantic import BaseModel
import os

class Settings(BaseModel):
    APP_NAME: str = os.getenv("APP_NAME", "AI FAQ Chatbot")
    APP_VERSION: str = os.getenv("APP_VERSION", "1.0.0")
    DB_PATH: str = os.getenv("DB_PATH", "chatbot.db")
    LOG_THRESHOLD: float = float(os.getenv("LOG_THRESHOLD", "0.25"))

settings = Settings()
