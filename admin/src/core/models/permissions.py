from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.models.permissions_roles import permissions_roles
from src.core.utils.db import BaseModel, db

if TYPE_CHECKING:
    from .roles import Role


class Permission(BaseModel):
    __tablename__ = "permissions"

    id: Mapped[int] = mapped_column(db.Integer, primary_key=True)

    name: Mapped[str] = mapped_column(db.String, unique=True, nullable=False)

    # relación hacia Role a través de la tabla role_permissions
    roles: Mapped[list["Role"]] = relationship(
        "Role", secondary=permissions_roles, back_populates="permissions"
    )
