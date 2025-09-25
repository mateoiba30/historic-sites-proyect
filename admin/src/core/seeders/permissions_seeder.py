from src.core.utils.db import db
from src.core.models.permissions import Permission
from src.core.models.roles import Role


def run():
    admin = db.session.query(Role).filter_by(name="admin").first()
    editor = db.session.query(Role).filter_by(name="editor").first()
    public = db.session.query(Role).filter_by(name="public").first()

    permissions = [
        # Permisos para usuario:
        Permission(name='user_index', roles=[admin, editor]),
        Permission(name='user_show', roles=[admin, editor]),
        Permission(name='user_new', roles=[admin]),
        Permission(name='user_update', roles=[admin]),
        Permission(name='user_destroy', roles=[admin]),
    ]

    for permission in permissions:
        exists = db.session.query(Permission).filter_by(name=permission.name).first()
        if not exists:
            db.session.add(permission)

    db.session.commit()
