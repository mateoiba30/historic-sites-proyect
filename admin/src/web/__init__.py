from datetime import datetime
from flask import Flask, render_template
from src.web.handlers import http_error
from dotenv import load_dotenv
import os
from src.core.utils.db import db_init_app
from src.core.utils import seeder
from src.web.controllers.login import login_bp
from src.web.controllers.users import users_bp
from src.core.utils.config import config
from src.cli.cli_actions import register_cli_commands
from src.web.jinja_filters import register_custom_jinja_filters
from src.core.utils.bcrypt import bcrypt_init_app
from src.core.utils.session import session_init_app

load_dotenv()

def create_app(env="development", static_folder="../../static"):
    app = Flask(__name__, static_folder=static_folder)
    # carpeta dentro de instance/ para archivos de sesión
    session_dir = os.path.join(app.instance_path, "flask_session")
    os.makedirs(session_dir, exist_ok=True)
    # Config generales
    app.config["SESSION_FILE_DIR"] = session_dir
    app.config.from_object(config[env])
    # Inicializar db con la app
    db_init_app(app)
    bcrypt_init_app(app)  # inicializamos bcrypt
    session_init_app(app)

    register_custom_jinja_filters(app)

    @app.route("/")
    def home():
        return render_template("pages/home.html")

    app.register_error_handler(401, http_error.unauthorized)
    app.register_error_handler(404, http_error.not_found)
    app.register_error_handler(500, http_error.internal_server_error)

    app.register_blueprint(login_bp)
    app.register_blueprint(users_bp)

    register_cli_commands(app)

    return app
