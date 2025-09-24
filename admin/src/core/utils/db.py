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
            users,
        )

        db.create_all()
    return db

def reset_db():
    from src.core.models import (
        feature_flags,
        permissions,
        roles,
        site_categories,
        site_events,
        sites,
        tags,
        users,
    )

    print("\n🧹 Iniciando limpieza de la base de datos...")
    BaseModel.metadata.drop_all(bind=db.engine)
    print("✅ Limpieza completada.", end="\n\n")

    print("🔧 Iniciando reconstrucción de la base de datos...")
    BaseModel.metadata.create_all(bind=db.engine)
    print("✅ Reconstrucción finalizada.", end="\n\n")

    print("🎉 La base de datos ha sido reiniciada con éxito.")


def seed_db():
    pass
