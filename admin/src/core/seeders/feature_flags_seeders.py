from src.core.models.feature_flags import FeatureFlag
from src.core.utils.db import db


def run():
    flags = [
        FeatureFlag(
            name="admin_maintenance_mode",
            description="Modo mantenimiento del sistema de administración",
            is_active=False,
            maintenance_message="El sistema de administración está en mantenimiento. Intente nuevamente más tarde.",
        ),
        FeatureFlag(
            name="portal_maintenance_mode",
            description="Modo mantenimiento del portal web",
            is_active=False,
            maintenance_message="Estamos realizando tareas de mantenimiento en el portal. Vuelva a intentarlo en unos minutos.",
        ),
        FeatureFlag(
            name="reviews_enabled",
            description="Permitir nuevas reseñas en el portal",
            is_active=True,
            maintenance_message="",
        ),
    ]
    for flag in flags:
        exists = db.session.query(FeatureFlag).filter_by(name=flag.name).first()
        if not exists:
            db.session.add(flag)

    db.session.commit()
