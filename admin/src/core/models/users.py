from sqlalchemy.orm import relationship
from src.core.utils.bcrypt import bcrypt
from src.core.utils.db import db, BaseModel
from sqlalchemy.orm import mapped_column, Mapped


class User(BaseModel):
    __tablename__ = "users"

    id = db.Column(db.BigInteger, primary_key=True)
    email = db.Column(db.String(200), unique=True, nullable=False)
    first_name = db.Column(db.String(200), nullable=False)
    last_name = db.Column(db.String(200), nullable=False)
    password = db.Column(db.String(128), nullable=False)
    enabled = db.Column(db.Boolean, nullable=False, default=True)
    role_id = db.Column(
        db.BigInteger,
        db.ForeignKey("roles.id", ondelete="RESTRICT", onupdate="RESTRICT"),
    )
    created_at = db.Column(
        db.DateTime, server_default=db.func.current_timestamp(), nullable=False
    )
    updated_at = db.Column(
        db.DateTime, server_default=db.func.current_timestamp(), nullable=False
    )

    # Relación con Role
    role = relationship("Role", back_populates="users")

    def __init__(self, **kwargs):
        kwargs["password"] = bcrypt.generate_password_hash(kwargs["password"]).decode(
            "utf-8"
        )
        super().__init__(**kwargs)

    @property
    def is_admin(self):
        """Devuelve true si el usuario es un administrador"""
        return self.role and self.role.name == "admin"

    def verify_password(self, password: str) -> bool:
        """Verifica que la contraseña ingresada coincida con el hash guardado."""
        return bcrypt.check_password_hash(self.password, password)
