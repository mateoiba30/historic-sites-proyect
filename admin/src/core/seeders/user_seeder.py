from src.core.factories.user_factory import HASHED_PASSWORD, UserFactory
from src.core.models.roles import Role
from src.core.models.users import User
from src.core.utils.db import db


def run():
    sysadmin = db.session.query(User).filter_by(email="sysadmin@example.com").first()
    if not sysadmin:
        db.session.add(
            User(
                email="sysadmin@example.com",
                first_name="System",
                last_name="Admin",
                role=db.session.query(Role).filter_by(name="admin").first(),
                is_sysadmin=True,
                password=HASHED_PASSWORD,
            )
        )

    admin = db.session.query(User).filter_by(email="admin@example.com").first()
    if not admin:
        db.session.add(
            User(
                email="admin@example.com",
                first_name="Admin",
                last_name="User",
                role=db.session.query(Role).filter_by(name="admin").first(),
                password=HASHED_PASSWORD,
            )
        )

    editor = db.session.query(User).filter_by(email="editor@example.com").first()
    if not editor:
        db.session.add(
            User(
                email="editor@example.com",
                first_name="Editor",
                last_name="User",
                role=db.session.query(Role).filter_by(name="editor").first(),
                password=HASHED_PASSWORD,
            )
        )

    moderator = db.session.query(User).filter_by(email="moderator@example.com").first()
    if not moderator:
        db.session.add(
            User(
                email="moderator@example.com",
                first_name="Moderator",
                last_name="User",
                role=db.session.query(Role).filter_by(name="moderator").first(),
                password=HASHED_PASSWORD,
            )
        )

    # Crear otros usuarios
    UserFactory.create_batch(40)

    db.session.commit()
