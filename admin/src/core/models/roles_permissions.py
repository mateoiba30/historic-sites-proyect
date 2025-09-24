from src.core.utils.db import db, BaseModel

roles_permissions = db.Table(
    "roles_permissions",
    BaseModel.metadata,
    db.Column("role_id", db.Integer, db.ForeignKey("roles.id"), primary_key=True),
    db.Column("permission_id", db.Integer, db.ForeignKey("permissions.id"), primary_key=True),
)
