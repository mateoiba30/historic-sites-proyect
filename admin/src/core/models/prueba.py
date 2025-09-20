from src.core.utils.db import db


class Prueba(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    description = db.Column(db.String(100))

    def __init__(self, name, description):
        self.name = name
        self.description = description
