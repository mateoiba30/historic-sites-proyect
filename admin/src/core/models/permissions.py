from typing import List, TYPE_CHECKING
from src.core.models.permissions_roles import permissions_roles
from src.core.utils.db import db
from sqlalchemy.orm import relationship
from sqlalchemy.orm import mapped_column, Mapped
from src.core.utils.db import BaseModel

if TYPE_CHECKING:
    from .roles import Role


class Permission(BaseModel):
    __tablename__ = "permissions"

    id: Mapped[int] = mapped_column(db.Integer, primary_key=True)

    name: Mapped[str] = mapped_column(db.String, unique=True, nullable=False)

    # relación hacia Role a través de la tabla role_permissions
    roles: Mapped[List["Role"]] = relationship(
        "Role", secondary=permissions_roles, back_populates="permissions"
    )
