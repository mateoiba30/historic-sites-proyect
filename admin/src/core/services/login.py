from typing import Optional
from src.core.utils.db import db
from src.core.models.users import Users


# Las funciones create_user y get_by_name son de prueba
def create_user(name: str, raw_password: str) -> Users:
    """Crea un usuario con contraseña hasheada."""
    user = Users(name=name, password=raw_password)
    db.session.add(user)
    db.session.commit()
    return user


def get_by_name(name: str) -> Optional[Users]:
    return Users.query.filter_by(name=name).first()


# aca va a contener la logica para el manejo de sesiones
def validate_user(name: str, plain_password: str) -> bool:
    """
    Verifica que el usuario exista y que la contraseña ingresada
    coincida con el hash guardado.
    """
    user = get_by_name(name)
    if not user:
        return False
    return user.verify_password(plain_password)
