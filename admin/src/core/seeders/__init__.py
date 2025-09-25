from src.core.seeders import permissions_seeder, roles_seeder, user_seeder


def seed():
    # El orden importa

    print("🌱 Sembrando roles...")
    roles_seeder.run()

    print("🌱 Sembrando permisos...")
    permissions_seeder.run()

    print("🌱 Sembrando usuarios...")
    user_seeder.run()

    print("🌳 Base de datos sembrada con éxito.")
