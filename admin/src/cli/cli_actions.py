from src.core.utils.db import reset_db
from src.core.utils.seeder import run


def register_cli_commands(app):
    """Registra los comandos CLI personalizados en la aplicación Flask."""

    @app.cli.command("seed-db")
    def seed_db():
        """Comando para poblar la base de datos con datos iniciales."""
        run()
        print("Base de datos poblada con datos iniciales.")

    @app.cli.command("reset-db")
    def reset_db_cli():
        """Comando para reiniciar la base de datos"""
        reset_db()
