import os
from flask_session import Session

session = Session()

def session_init(app):
    session.init_app(app)
