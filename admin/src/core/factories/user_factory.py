import factory
from faker import Faker
import random

from src.core.utils.bcrypt import bcrypt
from src.core.models.users import User
from src.core.models.roles import Role
from src.core.utils.db import db

fake = Faker()

HASHED_PASSWORD = bcrypt.generate_password_hash("password123").decode("utf-8")

class UserFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = User
        sqlalchemy_session = db.session
        sqlalchemy_session_persistence = "commit"

    first_name = factory.Faker('first_name')

    last_name = factory.Faker('last_name')

    password = HASHED_PASSWORD

    is_sysadmin = False

    email = factory.LazyAttributeSequence(
        lambda obj, n: (
            f"{obj.first_name.lower()}.{obj.last_name.lower()}.{n}@example.com"
        ).replace(" ", "")
    )

    role = factory.LazyFunction(
        lambda: random.choice(db.session.query(Role).all())
    )

    is_active = factory.Faker('boolean', chance_of_getting_true=80)

    is_blocked = factory.Faker('boolean', chance_of_getting_true=20)

    created_at = factory.Faker(
        'date_time_between',
        start_date="-7d",
        end_date="now"
    )

    updated_at = factory.LazyAttribute(lambda o: fake.date_time_between(
        start_date=o.created_at,
        end_date="now"
    ))
