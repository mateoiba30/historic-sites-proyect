from src.core.models.users import User
from src.core.utils.db import db


def run():
    """Función para popular la base de datos con datos iniciales en prueba."""
    sample_data = [
        User(name="Usuario 1", password="password1"),
        User(name="Usuario 2", password="password2"),
        User(name="Usuario 3", password="password3"),
    ]
    for item in sample_data:
        db.session.add(item)
    db.session.commit()
