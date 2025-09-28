from dotenv import load_dotenv
from flask import app
import os
from datetime import timedelta

load_dotenv()  # tener cuidado proi que en produ esto no sirve y hay que usar otra
# libreria para el os.getenv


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
    SQLALCHEMY_ENGINES = {"default": os.getenv("DATABASE_URL")}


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
