from flask import session, g, current_app
from src.core.services.users_service import get_user_by_email, get_user_by_id
from src.core.utils.bcrypt import bcrypt
from src.core.models.users import User
from src.core.models.permissions import Permission
from src.core.models.permissions_roles import permissions_roles
from src.core.utils.db import db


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
    user = get_user_by_email(email)

    if (
        user is None
        or not user.is_active
        or user.is_blocked
        or not verify_password(password, user.password)
    ):
        return False, "Usuario o contraseña incorrectos"


    session.clear()
    regenerate = getattr(current_app.session_interface, "regenerate", None)
    if callable(regenerate):
        regenerate(session)

    session["user_id"] = user.id
    g.user = user

    return True, "Sesión iniciada con éxito"


def logout():
    session.clear()


def can(user: User, permission: str) -> bool:
    """Función para verificar si un usuario posee cierto permiso"""
    if not user.is_active:
        return False

    if user.is_sysadmin:
        return True

    return (
        db.session.query(Permission)
        .join(permissions_roles)
        .filter(
            permissions_roles.c.role_id == user.role_id,
            Permission.name == permission,
        )
        .first() is not None
    )
