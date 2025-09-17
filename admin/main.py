from src.web import create_app
from core.utils.db import db

if __name__ == "__main__":
    app = create_app()

    with app.app_context():
        db.create_all()  # crea todas las tablas definidas en tus modelos

    app.run(debug=True)
