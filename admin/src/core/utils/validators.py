from src.core.utils.bcrypt import bcrypt


def verify_password(password: str, hashed_password: str) -> bool:
    """Verifica que la contraseña ingresada coincida con el hash guardado."""
    return bcrypt.check_password_hash(hashed_password, password)
