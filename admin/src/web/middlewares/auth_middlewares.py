from src.core.services.auth_service import load_session_user

def auth_middlewares(app):
    @app.before_request
    def load_user(): 
        load_session_user()
