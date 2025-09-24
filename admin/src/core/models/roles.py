from core.utils.db import db
from sqlalchemy.orm import relationship, mapped_column, Mapped
from core.utils.db import BaseModel


class Role(BaseModel):
    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(db.Integer, primary_key=True)

    name: Mapped[str] = mapped_column(db.String, unique=True, nullable=False)

    # relación inversa a User.role
    users = relationship("User", back_populates="role")

    # relación hacia Permission a través de la tabla role_permissions
    permissions = relationship(
        "Permission", secondary="role_permissions", back_populates="roles"
    )
