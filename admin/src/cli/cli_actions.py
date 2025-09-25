from src.core.utils.db import reset_db
from src.core.seeders import seed

def register_cli_commands(app):
    """Registra los comandos CLI personalizados en la aplicación Flask."""

    @app.cli.command("db-seed")
    def seed_db():
        """Comando para poblar la base de datos con datos iniciales."""
        seed()

    @app.cli.command("db-reset")
    def reset_db_cli():
        """Comando para reiniciar la base de datos"""
        reset_db()
