"""
Application configuration.
Reads values from environment variables (see .env.example).
"""
import os
from dotenv import load_dotenv

# Load variables from a .env file if present
load_dotenv()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    # Secret key used for sessions / CSRF tokens
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-me")

    # Database
    _raw_db_url = os.environ.get(
        "DATABASE_URL", "sqlite:///" + os.path.join(BASE_DIR, "database", "college.db")
    )
    if _raw_db_url.startswith("sqlite:///") and _raw_db_url != "sqlite:///:memory:":
        _db_path = _raw_db_url[len("sqlite:///"):]
        if not os.path.isabs(_db_path):
            _raw_db_url = "sqlite:///" + os.path.join(BASE_DIR, _db_path)
    DATABASE_URL = _raw_db_url
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Default admin credentials used ONLY by scripts/seed_database.py
    ADMIN_USERNAME = os.environ.get("ADMIN_USERNAME", "admin")
    ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "admin123")

    # NLP matching
    SIMILARITY_THRESHOLD = float(os.environ.get("SIMILARITY_THRESHOLD", "0.20"))

    # Session
    SESSION_COOKIE_HTTPONLY = True
    PERMANENT_SESSION_LIFETIME = 60 * 60 * 2  # 2 hours
