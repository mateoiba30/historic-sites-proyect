from src.core.utils.db import db


class Users(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(128), nullable=False)  # bcrypt genera ~60 chars

    def __init__(self, name: str, password: str):
        self.name = name
        # Importar bcrypt aquí para evitar el import circular
        from web import bcrypt

        self.password = bcrypt.generate_password_hash(password).decode("utf-8")

    def verify_password(self, password: str) -> bool:
        """Verifica que la contraseña ingresada coincida con el hash guardado."""
        from web import bcrypt

        return bcrypt.check_password_hash(self.password, password)
