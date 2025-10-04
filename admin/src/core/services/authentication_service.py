from flask import session, g, current_app
from src.core.services.users_service import get_user_by_email, get_user_by_id
from src.core.utils.bcrypt import bcrypt


def is_authenticated():
    """Devuelve si el usuario está autenticado o no"""
    return session.get("user_id") is not None


def load_session_user():
    g.user = get_user_by_id(session.get("user_id"))


def verify_password(password: str, hashed_password: str) -> bool:
    """Verifica que la contraseña ingresada coincida con el hash guardado."""
    return bcrypt.check_password_hash(hashed_password, password)


def login(email: str, password: str):
    user = get_user_by_email(email)

    if user is None or not verify_password(password, user.password):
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
