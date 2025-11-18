from src.core.seeders import (
    permissions_seeder,
    roles_seeder,
    user_seeder,
    site_categories_seeder,
    tags_seeder,
    provinces_seeder,
    feature_flags_seeders,
    sites_seeder,
)


def seed():
    # El orden importa

    print("🌱 Sembrando roles...")
    roles_seeder.run()

    print("🌱 Sembrando permisos...")
    permissions_seeder.run()

    print("🌱 Sembrando categorías...")
    site_categories_seeder.run()

    print("🌱 Sembrando tags...")
    tags_seeder.run()

    print("🌱 Sembrando usuarios...")
    user_seeder.run()

    print("🌱 Sembrando provincias...")
    provinces_seeder.run()
    
    print("🌱 Sembrando feature flags...")
    feature_flags_seeders.run()
    
    print("🌱 Sembrando sites...")
    sites_seeder.run()
    
    print("🌳 Base de datos sembrada con éxito.")
