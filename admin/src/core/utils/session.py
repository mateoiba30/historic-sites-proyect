from flask_session import Session

session = Session()

def session_init_app(app):
    session.init_app(app)
