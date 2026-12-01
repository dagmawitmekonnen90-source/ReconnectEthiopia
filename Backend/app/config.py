import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "dev-secret-key-change-this"
    )

    JWT_SECRET_KEY = os.getenv(
        "JWT_SECRET_KEY",
        "dev-jwt-secret-key-change-this"
    )

    _db_url = os.getenv("DATABASE_URL") or ""
    # Use the psycopg v3 driver for plain postgres:// / postgresql:// URLs
    if _db_url.startswith("postgres://"):
        _db_url = "postgresql://" + _db_url[len("postgres://"):]
    if _db_url.startswith("postgresql://"):
        _db_url = "postgresql+psycopg://" + _db_url[len("postgresql://"):]

    SQLALCHEMY_DATABASE_URI = _db_url or None

    SQLALCHEMY_TRACK_MODIFICATIONS = False