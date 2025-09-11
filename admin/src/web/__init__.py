from flask import Flask, render_template
from datetime import datetime

def create_app():
    app = Flask(__name__, static_folder="../../static")

    @app.route("/")
    def home():
        return render_template('home.html', current_year=datetime.now().year)

    return app
