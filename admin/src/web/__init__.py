from datetime import datetime
from flask import Flask, render_template
from web.handlers import http_error
from dotenv import load_dotenv
from flask_bcrypt import Bcrypt
import os

from core.utils.db import db
from web.controllers.prueba import prueba
from web.controllers.login import login_bp

load_dotenv()
bcrypt = Bcrypt()


def create_app(env="development", static_folder="../../static"):
    app = Flask(__name__, static_folder=static_folder)
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DB_URI")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Inicializar db con la app
    db.init_app(app)
    bcrypt.init_app(app)  # inicializamos bcrypt

    @app.route("/")
    def home():
        return render_template("home.html", current_year=datetime.now().year)

    app.register_error_handler(401, http_error.unauthorized)
    app.register_error_handler(404, http_error.not_found)
    app.register_error_handler(500, http_error.internal_server_error)

    app.register_blueprint(prueba)
    app.register_blueprint(login_bp)

    return app
