from datetime import datetime
from flask import Flask, render_template
from src.web.handlers import http_error


def create_app():
    app = Flask(__name__, static_folder="../../static")

    @app.route("/")
    def home():
        return render_template('home.html', current_year=datetime.now().year)

    app.register_error_handler(401, http_error.unauthorized)
    app.register_error_handler(404, http_error.not_found)
    app.register_error_handler(500, http_error.internal_server_error)

    return app
