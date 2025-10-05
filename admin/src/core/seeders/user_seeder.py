from src.core.utils.db import db
from src.core.models.users import User
from src.core.models.roles import Role
from src.core.factories.user_factory import UserFactory


def run():
    sysadmin = db.session.query(User).filter_by(email="sysadmin@example.com").first()
    if not sysadmin:
        sysadmin = UserFactory(
            email="sysadmin@example.com",
            first_name="System",
            last_name="Admin",
            role_id=db.session.query(Role).filter_by(name="admin").first(),
            is_sysadmin=True,
            is_active=True,
        )
        db.session.add(sysadmin)

    admin = db.session.query(User).filter_by(email="admin@example.com").first()
    if not admin:
        admin = UserFactory(
            email="admin@example.com",
            first_name="Admin",
            last_name="User",
            role_id=db.session.query(Role).filter_by(name="admin").first(),
            is_sysadmin=False,
            is_active=True,
        )
        db.session.add(admin)

    editor = db.session.query(User).filter_by(email="editor@example.com").first()
    if not editor:
        editor = UserFactory(
            email="editor@example.com",
            first_name="Editor",
            last_name="User",
            role_id=db.session.query(Role).filter_by(name="editor").first(),
            is_sysadmin=False,
            is_active=True,
        )
        db.session.add(editor)

    # Crear otros usuarios
    UserFactory.create_batch(40)

    db.session.commit()
