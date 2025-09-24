from src.core.utils.db import db, BaseModel

permissions_roles = db.Table(
    "permissions_roles",
    BaseModel.metadata,
    db.Column("role_id", db.Integer, db.ForeignKey("roles.id"), primary_key=True),
    db.Column(
        "permission_id", db.Integer, db.ForeignKey("permissions.id"), primary_key=True
    ),
)
