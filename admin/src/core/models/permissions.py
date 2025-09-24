from core.utils.db import db
from sqlalchemy.orm import relationship
from sqlalchemy.orm import mapped_column, Mapped
from core.utils.db import BaseModel


class Permission(BaseModel):
    __tablename__ = "permissions"

    id: Mapped[int] = mapped_column(db.Integer, primary_key=True)

    name: Mapped[str] = mapped_column(db.String, unique=True, nullable=False)

    # relación hacia Role a través de la tabla role_permissions
    roles = relationship(
        "Role", secondary="role_permissions", back_populates="permissions"
    )
