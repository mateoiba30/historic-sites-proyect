from core.utils.db import db
from sqlalchemy.orm import relationship

class Role(db.Model):
    __tablename__ = "roles"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String, unique=True, nullable=False)

    # relación inversa a User.role
    users = relationship("User", back_populates="role")

    # relación hacia Permission a través de la tabla role_permissions
    permissions = relationship(
        "Permission",
        secondary="role_permissions",
        back_populates="roles"
    )