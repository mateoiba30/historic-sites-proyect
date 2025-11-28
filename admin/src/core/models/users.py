from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.utils.bcrypt import bcrypt
from src.core.utils.db import BaseModel, db

if TYPE_CHECKING:
    from .reviews import Review
    from .roles import Role
    from .site_events import SiteEvent
    from .users_favourite_sites import UserFavouriteSite


class User(BaseModel):
    __tablename__ = "users"
    __repr_hidden__ = ("password",)

    id: Mapped[int] = mapped_column(db.BigInteger, primary_key=True)
    email: Mapped[str] = mapped_column(db.String(200), unique=True, nullable=False)
    first_name: Mapped[str] = mapped_column(db.String(200), nullable=False)
    last_name: Mapped[str] = mapped_column(db.String(200), nullable=False)
    password: Mapped[str] = mapped_column(db.String(128), nullable=True)
    is_active: Mapped[bool] = mapped_column(db.Boolean, nullable=False, default=True)
    is_blocked: Mapped[bool] = mapped_column(db.Boolean, nullable=False, default=False)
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
    events: Mapped[list["SiteEvent"]] = relationship(back_populates="user")
    favourite_sites: Mapped[list["UserFavouriteSite"]] = relationship(
        "UserFavouriteSite", back_populates="user"
    )
    reviews: Mapped[list["Review"]] = relationship(back_populates="user")

    @property
    def is_admin(self):
        """Devuelve true si el usuario es un administrador."""
        return self.role and self.role.name == "admin"

    def verify_password(self, password: str) -> bool:
        """Verifica que la contraseña ingresada coincida con el hash guardado."""
        return bcrypt.check_password_hash(self.password, password)
