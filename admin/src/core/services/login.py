from typing import Optional
from src.core.utils.db import db
from src.core.models.users import User
from src.core.utils.validators import verify_password


# Las funciones create_user y get_by_name son de prueba
def create_user(name: str, raw_password: str) -> User:
    """Crea un usuario con contraseña hasheada."""
    user = User(name=name, password=raw_password)
    db.session.add(user)
    db.session.commit()
    return user


def get_by_email(email: str) -> Optional[User]:
    return User.query.filter_by(email=email).first()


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
