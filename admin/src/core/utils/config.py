import os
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


class ProductionConfig(Config):
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "")
    DEBUG = False


class DevelopmentConfig(Config):
    SQLALCHEMY_DATABASE_URI = os.getenv("DB_URI")
    SQLALCHEMY_TRACK_MODIFICATIONS = False


class TestingConfig(Config):
    TESTING = True


config = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "testing": TestingConfig,
}
