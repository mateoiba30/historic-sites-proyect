import click
from src.core.seeders import seed
from src.core.utils.db import reset_db


def register_cli_commands(app):
    """Registra los comandos CLI personalizados en la aplicación Flask."""

    @app.cli.command("db-seed")
    def seed_db():
        """Comando para poblar la base de datos con datos iniciales."""
        seed()

    @app.cli.command("db-reset")
    @click.option(
        "-s",
        "--seed",
        "run_seed",
        is_flag=True,
        help="Poblar la base de datos después de reiniciarla.",
    )
    def reset_db_cli(run_seed):
        """Comando para reiniciar la base de datos."""
        reset_db()
        if run_seed:
            print("\n---\n")
            seed()
