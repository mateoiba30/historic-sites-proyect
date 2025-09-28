import random
import factory
from faker import Faker
from src.core.utils.db import db
from src.core.models.tags import Tag
from src.core.services.tags_service import generate_slug


fake = Faker()


class TagFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = Tag
        sqlalchemy_session = db.session
        sqlalchemy_session_persistence = "commit"

    name = factory.LazyFunction(
        lambda: " ".join(fake.unique.words(nb=random.randint(1, 3)))
    )

    slug = factory.LazyAttribute(lambda o: generate_slug(o.name))


    created_at = factory.Faker(
        'date_time_between',
        start_date="-7d",
        end_date="now"
    )

    updated_at = factory.LazyAttribute(lambda o: fake.date_time_between(
        start_date= o.created_at,
        end_date="now"
    ))

    is_active = factory.Faker("boolean", chance_of_getting_true=80)
