from typing import List, TYPE_CHECKING
from sqlalchemy.orm import relationship
from src.core.utils.bcrypt import bcrypt
from src.core.utils.db import db, BaseModel
from sqlalchemy.orm import mapped_column, Mapped
from datetime import datetime

if TYPE_CHECKING:
    from .roles import Role
    from .site_events import SiteEvent


class User(BaseModel):
    __tablename__ = "users"
    __repr_hidden__ = ["password"]

    id: Mapped[int] = mapped_column(db.BigInteger, primary_key=True)
    email: Mapped[str] = mapped_column(db.String(200), unique=True, nullable=False)
    first_name: Mapped[str] = mapped_column(db.String(200), nullable=False)
    last_name: Mapped[str] = mapped_column(db.String(200), nullable=False)
    password: Mapped[str] = mapped_column(db.String(128), nullable=False)
    is_active: Mapped[bool] = mapped_column(db.Boolean, nullable=False, default=True) #identifica tambien si está bloqueado
    is_deleted: Mapped[bool] = mapped_column(db.Boolean, nullable=False, default=False) #identifica si el usuario se eliminó (baja lógica)
    is_sysadmin: Mapped[bool] = mapped_column(db.Boolean, nullable=False, default=False)
    role_id: Mapped[int] = mapped_column(
        db.BigInteger,
        db.ForeignKey("roles.id", ondelete="RESTRICT", onupdate="RESTRICT"),
    )
    created_at: Mapped[datetime] = mapped_column(
        db.DateTime, server_default=db.func.current_timestamp(), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        db.DateTime, server_default=db.func.current_timestamp(), nullable=False
    )

    # Relaciones:
    role: Mapped["Role"] = relationship("Role", back_populates="users")
    events: Mapped[List["SiteEvent"]] = relationship(back_populates="user")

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
