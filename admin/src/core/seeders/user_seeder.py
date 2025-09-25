from src.core.utils.db import db
from src.core.models.users import User
from src.core.models.roles import Role
from src.core.factories.user_factory import UserFactory


def run():
    # Crear un super usuario:
    sysadmin = db.session.query(User).filter_by(email="sysadmin@admin.com").first()
    if not sysadmin:
        sysadmin = UserFactory(
            email="sysadmin@admin.com",
            first_name="System",
            last_name="Admin",
            role_id=db.session.query(Role).filter_by(name="admin").first(),
            is_sysadmin=True,
            is_active=True,
        )
        db.session.add(sysadmin)

    # Crear otros usuarios
    UserFactory.create_batch(60)

    db.session.commit()
