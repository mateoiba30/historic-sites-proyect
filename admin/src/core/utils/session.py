import os
from flask_session import Session

session = Session()

def session_init(app):
    # carpeta dentro de instance/ para archivos de sesión:
    session_dir = os.path.join(app.instance_path, "flask_session")
    os.makedirs(session_dir, exist_ok=True)

    # Config generales:
    app.config["SESSION_FILE_DIR"] = session_dir

    session.init_app(app)
