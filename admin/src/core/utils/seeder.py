from core.models.prueba import Prueba
from core.utils.db import db


def run():
    """Función para popular la base de datos con datos iniciales en prueba."""
    sample_data = [
        Prueba(name="Elemento 1", description="Descripción del elemento 1"),
        Prueba(name="Elemento 2", description="Descripción del elemento 2"),
        Prueba(name="Elemento 3", description="Descripción del elemento 3"),
    ]
    for item in sample_data:
        db.session.add(item)
    db.session.commit()
