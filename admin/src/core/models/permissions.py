from core.utils.db import db
from sqlalchemy.orm import relationship

class Permission(db.Model):
    __tablename__ = "permissions"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String, unique=True, nullable=False)

    # relación hacia Role a través de la tabla role_permissions
    roles = relationship(
        "Role",
        secondary="role_permissions",
        back_populates="permissions"
    )
    