from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.models.permissions_roles import permissions_roles
from src.core.utils.db import BaseModel, db

if TYPE_CHECKING:
    from .permissions import Permission
    from .users import User


class Role(BaseModel):
    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(db.Integer, primary_key=True)

    name: Mapped[str] = mapped_column(db.String, unique=True, nullable=False)
    display_name: Mapped[str] = mapped_column(db.String, nullable=False)
    # relación inversa a User.role
    users: Mapped[list["User"]] = relationship("User", back_populates="role")

    # relación hacia Permission a través de la tabla role_permissions
    permissions: Mapped[list["Permission"]] = relationship(
        "Permission", secondary=permissions_roles, back_populates="roles"
    )
