from flask import Flask, render_template

def create_app():
    app = Flask(__name__, static_folder="../../static")

    @app.route("/")
    def home():
        return render_template('home.html')

    return app
