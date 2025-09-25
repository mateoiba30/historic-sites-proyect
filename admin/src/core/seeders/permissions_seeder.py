from src.core.utils.db import db
from src.core.models.permissions import Permission


def run():
    permissions = [
        # Permisos para usuario:
        Permission(name='user_index'),
        Permission(name='user_show'),
        Permission(name='user_new'),
        Permission(name='user_update'),
        Permission(name='user_destroy'),
    ]

    for permission in permissions:
        exists = db.session.query(Permission).filter_by(name=permission.name).first()
        if not exists:
            db.session.add(permission)

    db.session.commit()
