from src.core.models.users import User
from src.core.models.permissions import Permission
from src.core.models.permissions_roles import permissions_roles
from src.core.utils.db import db


def can(user: User, permission: str) -> bool:
    """Función para verificar si un usuario posee cierto permiso"""
    if not user.is_active:
        return False

    if user.is_sysadmin:
        return True

    return (
        db.session.query(Permission)
        .join(permissions_roles)
        .filter(
            permissions_roles.c.role_id == user.role_id,
            Permission.name == permission,
        )
        .exists()
        .scalar()
    )
