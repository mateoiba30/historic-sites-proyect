from src.core.utils.db import db
from src.core.models.roles import Role


def run():
    roles = [
        Role(name="admin", display_name="Administrador"),
        Role(name="editor", display_name="Editor"),
        Role(name="moderator", display_name="Moderador"),
        Role(name="public_user", display_name="Usuario público"),
    ]

    for role in roles:
        exists = db.session.query(Role).filter_by(name=role.name).first()
        if not exists:
            db.session.add(role)

    db.session.commit()
