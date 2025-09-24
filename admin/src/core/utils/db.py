from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase

db = SQLAlchemy()


def db_init_app(app):
    db.init_app(app)
    with app.app_context():
        db.create_all()
    return db


def seed_db():
    pass


class BaseModel(DeclarativeBase):
    pass
