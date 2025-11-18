import os
from dotenv import load_dotenv
from flask import Flask, redirect, url_for, g

from src.api import create_api
from src.core.utils.config import config
from src.core.utils.bcrypt import bcrypt_init
from src.core.utils.csrf import csrf_init
from src.core.utils.db import db_init
from src.core.utils.session import session_init
from src.core.utils.logging_config import setup_logging
from src.core.utils.storage import storage_init
from src.web.controllers import register_web_blueprints
from src.web.utils.jinja_filters import register_custom_jinja_filters
from src.web.handlers.http_errors import register_error_handlers
from src.web.middlewares import register_middlewares
from src.web.utils.jinja_functions import register_custom_jinja_functions
from src.core.services.auth_service import is_authenticated


load_dotenv()


def create_app(env="development", static_folder="../../static"):
    app = Flask(__name__, static_folder=static_folder)

    app.config.from_object(config[env])
    print("------------------APP CONFIG------------------", app.config)
    # Initializers:
    setup_logging(app)
    bcrypt_init(app)
    csrf_init(app)
    db_init(app)
    session_init(app)
    storage_init(app)

    # Registers:
    register_web_blueprints(app)
    register_custom_jinja_filters(app)
    register_custom_jinja_functions(app)
    register_error_handlers(app)
    register_middlewares(app)

    if env == "development":
        from src.cli.cli_actions import register_cli_commands

        register_cli_commands(app)

    if app.config.get("OAUTHLIB_INSECURE_TRANSPORT"):
        os.environ["OAUTHLIB_INSECURE_TRANSPORT"] = "1"
    else:
        os.environ.pop("OAUTHLIB_INSECURE_TRANSPORT", None)

    @app.get("/")
    def home():
        if not is_authenticated():
            return redirect(url_for("auth.login"))
        if g.user.role.name == "moderator":
            return redirect(url_for("reviews.index"))
        return redirect(url_for("sites.index"))

    create_api(app)

    return app
