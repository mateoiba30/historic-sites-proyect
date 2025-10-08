from flask import session, g, current_app
from src.core.services.users_service import get_user_by_email, get_user_by_id
from src.core.utils.bcrypt import bcrypt
from src.core.models.users import User
from src.core.models.permissions import Permission
from src.core.models.permissions_roles import permissions_roles
from src.core.utils.db import db
from src.core.utils.logging_config import get_logger

logger = get_logger(__name__)


def is_authenticated():
    """Devuelve si el usuario está autenticado o no"""
    return session.get("user_id") is not None


def current_user():
    return get_user_by_id(session.get("user_id") if is_authenticated() else None)

def load_session_user():
    g.user = current_user()
    
def verify_password(password: str, hashed_password: str) -> bool:
    """Verifica que la contraseña ingresada coincida con el hash guardado."""
    return bcrypt.check_password_hash(hashed_password, password)


def login(email: str, password: str):
    logger.info(f"Intento de login para: {email}")
    user = get_user_by_email(email)

    if user is None:
        logger.warning(f"Intento de login con email inexistente: {email}")
        return False, "Usuario o contraseña incorrectos"
    
    if not user.is_active:
        logger.warning(f"Intento de login con usuario inactivo: {email}")
        return False, "Usuario o contraseña incorrectos"
    
    if user.is_blocked:
        logger.warning(f"Intento de login con usuario bloqueado: {email}")
        return False, "Usuario o contraseña incorrectos"
    
    if not verify_password(password, user.password):
        logger.warning(f"Intento de login con contraseña incorrecta: {email}")
        return False, "Usuario o contraseña incorrectos"

    try:
        session.clear()
        regenerate = getattr(current_app.session_interface, "regenerate", None)
        if callable(regenerate):
            regenerate(session)

        session["user_id"] = user.id
        session["user_email"] = user.email  # Para logging
        g.user = user
        
        logger.info(f"Login exitoso para usuario: {email}")
        return True, "Sesión iniciada con éxito"
    except Exception as e:
        logger.error(f"Error durante el login para {email}: {str(e)}")
        return False, "Error interno del servidor"


def logout():
    user_email = session.get('user_email', 'Usuario desconocido')
    logger.info(f"Logout para usuario: {user_email}")
    session.clear()


def can(user: User, permission: str) -> bool:
    """Función para verificar si un usuario posee cierto permiso"""
    if not user.is_active:
        logger.debug(f"Permiso {permission} denegado - usuario inactivo: {user.email}")
        return False

    if user.is_sysadmin:
        logger.debug(f"Permiso {permission} concedido - usuario sysadmin: {user.email}")
        return True

    has_permission = (
        db.session.query(Permission)
        .join(permissions_roles)
        .filter(
            permissions_roles.c.role_id == user.role_id,
            Permission.name == permission,
        )
        .first() is not None
    )
    
    if has_permission:
        logger.debug(f"Permiso {permission} concedido para usuario: {user.email}")
    else:
        logger.debug(f"Permiso {permission} denegado para usuario: {user.email}")
    
    return has_permission
