from src.core.services.authentication_service import load_session_user, is_authenticated

def auth_middlewares(app):
    @app.before_request
    def load_user():
        if is_authenticated():
            load_session_user()
