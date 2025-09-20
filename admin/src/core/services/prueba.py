from src.core.utils.db import db
from src.core.models.prueba import Prueba


def agregar_prueba(new_prueba: Prueba):
    db.session.add(new_prueba)
    db.session.commit()


def obtener_pruebas():
    return Prueba.query.all()
