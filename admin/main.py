from src.web import create_app
from core.utils.db import db

if __name__ == "__main__":
    app = create_app()

    app.run(debug=True)
