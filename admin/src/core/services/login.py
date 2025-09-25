from typing import Optional
from src.core.utils.db import db
from src.core.models.users import User
from src.core.utils.validators import verify_password
from src.core.services.user_services import get_by_email


# aca va a contener la logica para el manejo de sesiones
def validate_user(email: str, plain_password: str) -> bool:
    """
    Verifica que el usuario exista y que la contraseña ingresada
    coincida con el hash guardado.
    """
    user = get_by_email(email)
    if not user:
        return False
    return verify_password(plain_password, user.password)
