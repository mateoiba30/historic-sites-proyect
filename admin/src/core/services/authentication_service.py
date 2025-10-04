from flask import session

from src.core.services.users_service import get_user_by_email
from src.core.utils.bcrypt import bcrypt


def is_authenticated():
    return session.get("user") is not None


def validate_user(email: str, plain_password: str) -> bool:
    """
    Verifica que el usuario exista y que la contraseña ingresada
    coincida con el hash guardado.
    """
    user = get_user_by_email(email)
    if not user:
        return False
    return verify_password(plain_password, user.password)


def verify_password(password: str, hashed_password: str) -> bool:
    """Verifica que la contraseña ingresada coincida con el hash guardado."""
    return bcrypt.check_password_hash(hashed_password, password)
