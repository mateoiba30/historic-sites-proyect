from dotenv import load_dotenv
from flask import Flask, redirect, url_for

# from src.cli.cli_actions import register_cli_commands

from src.core.utils.config import config
from src.core.utils.bcrypt import bcrypt_init
from src.core.utils.csrf import csrf_init
from src.core.utils.db import db_init
from src.core.utils.session import session_init
from src.web.controllers import register_blueprints
from src.web.utils.jinja_filters import register_custom_jinja_filters
from src.web.handlers.http_errors import register_error_handlers
from src.web.middlewares import register_middlewares
from src.web.utils.jinja_functions import register_custom_jinja_functions
from src.core.services.auth_service import is_authenticated

load_dotenv()


def create_app(env="development", static_folder="../../static"):
    app = Flask(__name__, static_folder=static_folder)

    app.config.from_object(config[env])

    print(f"------------------------------- App environment: {env}")
    print(f"------------------------------- Debug: {app.config[env]}")

    # Initializers:
    bcrypt_init(app)
    csrf_init(app)
    db_init(app)
    session_init(app)

    # Registers:
    register_blueprints(app)
    # register_cli_commands(app)
    register_custom_jinja_filters(app)
    register_custom_jinja_functions(app)
    register_error_handlers(app)
    register_middlewares(app)

    @app.get("/")
    def home():
        return redirect(
            url_for("sites.index") if is_authenticated() else url_for("auth.login")
        )

    return app
