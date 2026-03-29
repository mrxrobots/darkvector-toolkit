from dotenv import load_dotenv
import os

load_dotenv()


class Settings:
    APP_ENV: str = os.getenv("APP_ENV", "development")
    RATE_LIMIT: int = int(os.getenv("RATE_LIMIT", 10))
    ALLOWED_ORIGINS: list = os.getenv(
        "ALLOWED_ORIGINS", "http://localhost:8000"
    ).split(",")
    OLLAMA_MODEL: str = os.getenv("OLLAMA_MODEL", "llama3")


settings = Settings()
