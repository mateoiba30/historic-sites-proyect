from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase


class BaseModel(DeclarativeBase):
    __abstract__ = True
    __repr_hidden__ = []

    def __repr__(self) -> str:
        """Retorna un string con una representación del modelo, ignorando los campos incluidos en `__repr_hidden__`"""
        # Usar los nombres de atributo del mapper en lugar de los nombres de columna de la tabla
        mapper = self.__mapper__
        columns = [attr.key for attr in mapper.column_attrs]
        hidden = set(getattr(self, "__repr_hidden__", []))

        # armar pares campo=valor
        values = ", ".join(
            f"{col}={getattr(self, col)!r}"
            for col in columns
            if col not in hidden and hasattr(self, col)
        )

        return f"<{self.__class__.__name__} {values}>"


db = SQLAlchemy(model_class=BaseModel)


def db_init(app):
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
            site_images,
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
