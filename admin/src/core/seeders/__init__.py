from src.core.seeders import (
    feature_flags_seeders,
    permissions_seeder,
    provinces_seeder,
    roles_seeder,
    site_categories_seeder,
    tags_seeder,
    user_seeder,
)


def seed():
    # El orden importa

    roles_seeder.run()

    permissions_seeder.run()

    site_categories_seeder.run()

    tags_seeder.run()

    user_seeder.run()

    provinces_seeder.run()

    feature_flags_seeders.run()

