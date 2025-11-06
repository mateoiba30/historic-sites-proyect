from src.core.utils.db import db
from src.core.models.permissions import Permission
from src.core.models.roles import Role


def run():
    admin = db.session.query(Role).filter_by(name="admin").first()
    editor = db.session.query(Role).filter_by(name="editor").first()
    moderator = db.session.query(Role).filter_by(name="moderator").first()

    permissions = [
        # Permisos para sites:
        Permission(name='sites_index', roles=[admin, editor]),
        Permission(name='sites_show', roles=[admin, editor]),
        Permission(name='sites_create', roles=[admin, editor]),
        Permission(name='sites_edit', roles=[admin, editor]),
        Permission(name='sites_destroy', roles=[admin]),
        Permission(name='sites_restore', roles=[]),  # solo sysadmin
        Permission(name='sites_csv', roles=[admin]),
        Permission(name='site_events_index', roles=[admin, editor]),

        # Permisos para tags:
        Permission(name='tags_index', roles=[admin, editor]),
        Permission(name='tags_create', roles=[admin, editor]),
        Permission(name='tags_edit', roles=[admin, editor]),
        Permission(name='tags_destroy', roles=[admin, editor]),
        Permission(name='tags_restore', roles=[]),  # solo sysadmin

        # Permisos para users:
        Permission(name='users_index', roles=[admin]),
        Permission(name='users_show', roles=[admin]),
        Permission(name='users_create', roles=[admin]),
        Permission(name='users_edit', roles=[admin]),
        Permission(name='users_destroy', roles=[admin]),
        Permission(name='users_restore', roles=[]),  # solo sysadmin
        Permission(name='users_block', roles=[admin]),

        # Permisos para reviews:
        Permission(name='reviews_index', roles=[admin, editor, moderator]),
        Permission(name='reviews_show', roles=[admin, editor, moderator]),
        Permission(name='reviews_approve', roles=[admin, editor, moderator]),
        Permission(name='reviews_reject', roles=[admin, editor, moderator]),
        Permission(name='reviews_destroy', roles=[admin, editor, moderator]),

        # Permisos para feature flags:
        Permission(name='feature_flag_index', roles=[]),   # solo sysadmin
        Permission(name='feature_flag_toggle', roles=[]),  # solo sysadmin
    ]

    for permission in permissions:
        exists = db.session.query(Permission).filter_by(name=permission.name).first()
        if not exists:
            db.session.add(permission)

    db.session.commit()
