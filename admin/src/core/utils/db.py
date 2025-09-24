from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase


class BaseModel(DeclarativeBase):
    pass


db = SQLAlchemy(model_class=BaseModel)


def db_init_app(app):
    db.init_app(app)
    with app.app_context():
        from src.core.models import (
            feature_flags,
            permissions,
            roles,
            site_categories,
            site_events,
            sites,
            tags,
            users
        )

        db.create_all()
    return db


def seed_db():
    pass
