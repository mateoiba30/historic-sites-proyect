from datetime import datetime
from flask import Flask, render_template
from src.web.handlers import http_error
from dotenv import load_dotenv
from flask_bcrypt import Bcrypt
import os
from flask_session import Session
from src.core.utils.db import db
from src.web.controllers.prueba import prueba
from src.web.controllers.login import login_bp
from datetime import timedelta

load_dotenv()
bcrypt = Bcrypt()
sess = Session()


def create_app(env="development", static_folder="../../static"):
    app = Flask(__name__, static_folder=static_folder)

    # carpeta dentro de instance/ para archivos de sesión
    session_dir = os.path.join(app.instance_path, "flask_session")
    os.makedirs(session_dir, exist_ok=True)
    # Config generales

    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DB_URI")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    # secret key para firmar las sessions
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "clave-secreta")
    # -------- CONFIGURACIÓN DE SESSION EN FILESYSTEM --------
    app.config["SESSION_TYPE"] = "filesystem"
    app.config["SESSION_FILE_DIR"] = session_dir
    app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(minutes=30)
    app.config["SESSION_FILE_THRESHOLD"] = 500  # opcional

    # Inicializar db con la app
    db.init_app(app)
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

    return app
