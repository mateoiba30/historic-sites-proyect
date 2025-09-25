import random
import factory

from src.core.models.users import User
from src.core.models.roles import Role
from src.core.utils.db import db

class UserFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = User
        sqlalchemy_session = db.session
        sqlalchemy_session_persistence = "commit"

    first_name = factory.Faker('first_name')
    last_name = factory.Faker('last_name')
    email = factory.LazyAttributeSequence(
        lambda obj, n: (
            f"{obj.first_name.lower()}.{obj.last_name.lower()}.{n}@{factory.Faker('free_email_domain')}"
        ).replace(" ", "")
    )
    is_active = factory.Faker('boolean', chance_of_getting_true=80)
    role = factory.LazyAttribute(
        lambda obj: random.choice(db.session.query(Role).all())
    )

    password = "password123"
    is_sysadmin = False
