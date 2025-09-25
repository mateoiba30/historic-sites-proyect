from typing import List, TYPE_CHECKING
from src.core.models.permissions_roles import permissions_roles
from src.core.utils.db import db
from sqlalchemy.orm import relationship, mapped_column, Mapped
from src.core.utils.db import BaseModel

if TYPE_CHECKING:
    from .users import User
    from .permissions import Permission


class Role(BaseModel):
    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(db.Integer, primary_key=True)

    name: Mapped[str] = mapped_column(db.String, unique=True, nullable=False)
    display_name: Mapped[str] = mapped_column(db.String, nullable=False)
    # relación inversa a User.role
    users: Mapped[List["User"]] = relationship("User", back_populates="role")

    # relación hacia Permission a través de la tabla role_permissions
    permissions: Mapped[List["Permission"]] = relationship(
        "Permission", secondary=permissions_roles, back_populates="roles"
    )
