from dotenv import load_dotenv
from flask import Flask, render_template

from src.core.utils.csrf import csrf_init
from src.core.utils.config import config

from src.core.utils.bcrypt import bcrypt_init
from src.core.utils.db import db_init
from src.core.utils.session import session_init

from web.controllers import register_blueprints
from src.cli.cli_actions import register_cli_commands
from src.web.jinja_filters import register_custom_jinja_filters
from web.handlers import register_error_handlers

load_dotenv()

def create_app(env="development", static_folder="../../static"):
    app = Flask(__name__, static_folder=static_folder)

    app.config.from_object(config[env])

    # Initializers:
    bcrypt_init(app)
    csrf_init(app)
    db_init(app)
    session_init(app)

    # Registers:
    register_blueprints(app)
    register_cli_commands(app)
    register_custom_jinja_filters(app)
    register_error_handlers(app)


    @app.route("/")
    def home():
        # TODO: reemplazar por redirect a /sites
        return render_template("pages/home.html")

    return app
