from src.web.middlewares.auth_middlewares import auth_middlewares

def register_middlewares(app):
    auth_middlewares(app)
