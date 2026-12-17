import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Application configuration loaded strictly from environment variables."""

    SECRET_KEY = os.getenv("SECRET_KEY", "ecotrack-dev-secret-change-in-prod")
    FLASK_ENV = os.getenv("FLASK_ENV", "development")
    PORT = int(os.getenv("PORT", "5000"))

    CORS_ORIGINS = [
        origin.strip()
        for origin in os.getenv("CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(",")
        if origin.strip()
    ]

    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "").strip()
    GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile").strip()

    CARBON_INTERFACE_API_KEY = os.getenv("CARBON_INTERFACE_API_KEY", "").strip()
    CARBON_INTERFACE_BASE_URL = "https://www.carboninterface.com/api/v1"
    CARBON_INTERFACE_TIMEOUT_SECONDS = float(os.getenv("CARBON_INTERFACE_TIMEOUT_SECONDS", "5"))

    FIREBASE_PROJECT_ID = os.getenv("FIREBASE_PROJECT_ID", "").strip()
    FIREBASE_CREDENTIALS_PATH = os.getenv("FIREBASE_CREDENTIALS_PATH", "").strip()

    DEMO_MODE_ALLOWED = os.getenv("DEMO_MODE_ALLOWED", "true").lower() in ("1", "true", "yes")
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    LOCAL_DATA_FILE = os.getenv("LOCAL_DATA_FILE", os.path.join(BASE_DIR, "data", "local_store.json"))
