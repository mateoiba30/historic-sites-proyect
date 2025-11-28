import logging
from datetime import UTC, datetime

from sqlalchemy.orm import joinedload

from src.core.models.feature_flags import FeatureFlag
from src.core.utils.db import db

logging.basicConfig(level=logging.INFO)


def get_flag(name_flag: str) -> FeatureFlag | None:
    """
    Retorna el flag correspondiente al nombre pasado como parámetro
    Si el mismo existe.
    """
    return (
        db.session.query(FeatureFlag)
        .options(joinedload(FeatureFlag.updater))
        .filter_by(name=name_flag)
        .first()
    )


def list_flags() -> list[FeatureFlag]:
    # Retorna todos los feature flags existentes con la relación del usuario que los modificó
    return db.session.query(FeatureFlag).options(joinedload(FeatureFlag.updater)).all()


def toggle_flag(
    flag: FeatureFlag, user_id: int, maintenance_message: str | None = None
) -> FeatureFlag:
    """
    Se invierte el estado del flag y se registran datos del hecho para auditoría
    Dependiendo del flag, incluye mensaje de mantenimiento o no.
    """
    old_state = flag.is_active
    new_state = not flag.is_active  # Estado al que vamos a cambiar

    # Validar que maintenance_message sea obligatorio al activar portal_maintenance_mode
    if flag.name == "portal_maintenance_mode" and not old_state and new_state:
        if not maintenance_message or not maintenance_message.strip():
            msg = "El mensaje de mantenimiento es obligatorio al activar el modo de mantenimiento del portal."
            raise ValueError(
                msg
            )

        # Validar longitud máxima del mensaje (255 caracteres)
        if len(maintenance_message.strip()) > 255:
            msg = "El mensaje de mantenimiento no puede exceder 255 caracteres."
            raise ValueError(
                msg
            )

    # Validar que maintenance_message sea obligatorio al activar admin_maintenance_mode
    if flag.name == "admin_maintenance_mode" and not old_state and new_state:
        if not maintenance_message or not maintenance_message.strip():
            msg = "El mensaje de mantenimiento es obligatorio al activar el modo de mantenimiento del sistema de administración."
            raise ValueError(
                msg
            )

        # Validar longitud máxima del mensaje (255 caracteres)
        if len(maintenance_message.strip()) > 255:
            msg = "El mensaje de mantenimiento no puede exceder 255 caracteres."
            raise ValueError(
                msg
            )

    flag.is_active = new_state  # Invertimos el estado del flag

    # Actualizamos el mensaje de mantenimiento solo si se recibe uno como parámetro, sino se usa el default
    if maintenance_message is not None:
        flag.maintenance_message = maintenance_message

    # Registramos datos para auditoría
    flag.updated_by = user_id
    flag.updated_at = datetime.now(
        UTC
    )  # datetime.now(timezone.utc) te da el horario coordinado universalmente

    db.session.commit()

    logging.info(
        "Feature flag '%s' actualizado por user=%s: %s -> %s, mensaje='%s'",
        flag.name,
        user_id,
        old_state,
        flag.is_active,
        flag.maintenance_message,
    )

    return flag
