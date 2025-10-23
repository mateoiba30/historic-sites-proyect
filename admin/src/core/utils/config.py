import os
import logging
from datetime import timedelta


class Config:
    TESTING = False
    SECRET_KEY = "secret_key"
    SESSION_TYPE = "filesystem"
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_size": 10,
        "pool_pre_ping": True,
        "pool_recycle": 60,
    }
    # -------- CONFIGURACIÓN DE SESSION EN FILESYSTEM --------
    PERMANENT_SESSION_LIFETIME = timedelta(minutes=30)
    SESSION_FILE_THRESHOLD = 500  # opcional

    # -------- CONFIGURACIÓN DE LOGGING --------
    LOG_LEVEL = logging.INFO
    LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    LOG_FILE = "app.log"


class ProductionConfig(Config):
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "")
    DEBUG = False


class DevelopmentConfig(Config):
    SQLALCHEMY_DATABASE_URI = os.getenv("DB_URI")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    MINIO_SERVER = "localhost:9000"
    MINIO_ACCESS_KEY = "admin"
    MINIO_SECRET_KEY = "admin12345"
    MINIO_SECURE = False
    MINIO_BUCKET = "grupo27"


class TestingConfig(Config):
    TESTING = True


config = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "testing": TestingConfig,
}
