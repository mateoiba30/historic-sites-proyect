from src.web.middlewares.auth_middlewares import auth_middlewares
from src.web.middlewares.feature_flags_middlewares import feature_flag_middlewares


def register_middlewares(app):
    auth_middlewares(app)
    feature_flag_middlewares(app)
