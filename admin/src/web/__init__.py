from datetime import datetime
from flask import Flask, render_template
from web.handlers import http_error
from dotenv import load_dotenv
from flask_bcrypt import Bcrypt
import os
from flask_session import Session
from core.utils.db import *
from core.utils import seeder
from web.controllers.prueba import prueba
from web.controllers.login import login_bp
from core.utils.config import config

bcrypt = Bcrypt()
sess = Session()


def create_app(env="development", static_folder="../../static"):
    app = Flask(__name__, static_folder=static_folder)
    # carpeta dentro de instance/ para archivos de sesión
    session_dir = os.path.join(app.instance_path, "flask_session")
    os.makedirs(session_dir, exist_ok=True)

    # Config generales
    app.config["SESSION_FILE_DIR"] = session_dir
    app.config.from_object(config[env])

    # Inicializar db con la app
    init_app(app)
    bcrypt.init_app(app)  # inicializamos bcrypt
    sess.init_app(app)

    @app.route("/")
    def home():
        return render_template("home.html", current_year=datetime.now().year)

    app.register_error_handler(401, http_error.unauthorized)
    app.register_error_handler(404, http_error.not_found)
    app.register_error_handler(500, http_error.internal_server_error)

    app.register_blueprint(prueba)
    app.register_blueprint(login_bp)

    # cli comands

    @app.cli.command("seed-db")
    def seed_db_command():
        """Popula la base de datos con datos iniciales."""
        seeder.run()
        print("Base de datos poblada.")

    return app
