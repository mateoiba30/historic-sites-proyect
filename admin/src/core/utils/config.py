import logging
from datetime import timedelta
from os import getenv
from types import MappingProxyType


class Config:
    TESTING = False

    SECRET_KEY = getenv("SECRET_KEY")
    PAGINATION_SIZE = int(getenv("PAGINATION_SIZE", "24"))

    # OAuth Google:
    GOOGLE_CLIENT_ID = getenv("GOOGLE_CLIENT_ID")
    GOOGLE_CLIENT_SECRET = getenv("GOOGLE_CLIENT_SECRET")

    # JWT:
    JWT_TOKEN_LOCATION = ("cookies",)
    JWT_COOKIE_SECURE = True  # HTTPS required in production
    JWT_COOKIE_HTTPONLY = True
    JWT_COOKIE_SAMESITE = "Lax"  # CSRF protection
    JWT_COOKIE_CSRF_PROTECT = False  # Disabled: cookies don't need CSRF protection
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)
    JWT_SECRET_KEY = getenv("JWT_SECRET_KEY")

    # Logging:
    LOG_LEVEL = logging.INFO
    LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    LOG_FILE = "app.log"

    # MinIO:
    MINIO_SERVER = getenv("MINIO_SERVER")
    MINIO_ACCESS_KEY = getenv("MINIO_ACCESS_KEY")
    MINIO_SECRET_KEY = getenv("MINIO_SECRET_KEY")
    MINIO_SECURE = getenv("MINIO_SECURE", "true").lower() == "true"
    MINIO_BUCKET = getenv("MINIO_BUCKET")

    # Session:
    SESSION_TYPE = "filesystem"
    SESSION_FILE_THRESHOLD = 500  # opcional
    PERMANENT_SESSION_LIFETIME = timedelta(minutes=30)

    # SQLAlchemy:
    SQLALCHEMY_DATABASE_URI = getenv("DATABASE_URL")
    SQLALCHEMY_ENGINE_OPTIONS = MappingProxyType(
        {
            "pool_size": 10,
            "pool_pre_ping": True,
            "pool_recycle": 60,
        }
    )

    PORTAL_BASE_URL = None


class ProductionConfig(Config):
    DEBUG = False

    # OAuth security flag
    OAUTHLIB_INSECURE_TRANSPORT = False

    PORTAL_BASE_URL = "https://grupo27.proyecto2025.linti.unlp.edu.ar/"


class DevelopmentConfig(Config):
    DEBUG = True

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    MINIO_SECURE = False

    # Allow HTTP in development
    JWT_COOKIE_SECURE = False

    # OAuth security flag - allow insecure transport for local development
    OAUTHLIB_INSECURE_TRANSPORT = True

    PORTAL_BASE_URL = "http://localhost:5173/"


class TestingConfig(Config):
    TESTING = True


config = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "testing": TestingConfig,
}
